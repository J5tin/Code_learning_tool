import java.io.BufferedReader;
import java.io.ByteArrayOutputStream;
import java.io.IOException;
import java.io.InputStreamReader;
import java.io.PrintStream;
import java.nio.charset.StandardCharsets;
import java.nio.file.Path;
import java.util.List;
import com.sun.source.tree.*;
import com.sun.source.util.JavacTask;
import com.sun.source.util.TreePathScanner;
import com.sun.source.util.Trees;
import javax.tools.JavaCompiler;
import javax.tools.ToolProvider;

/**
 * Keeps one Java compiler ready, so that a check does not wait for javac to start.
 * Request: the number of arguments on a line, then one argument per line.
 * Reply: "exit-code byte-count" on a line, then that many bytes of messages.
 * Instead of compiler options, "--shape", a rule and a file ask whether that file follows
 * the rule; see Shape.
 * It stops when its input ends, so it never outlives the runner.
 */
class CompileServer {
  public static void main(String[] args) throws IOException {
    JavaCompiler compiler = ToolProvider.getSystemJavaCompiler();
    BufferedReader requests =
        new BufferedReader(new InputStreamReader(System.in, StandardCharsets.UTF_8));
    PrintStream replies = System.out;
    for (String line = requests.readLine(); line != null; line = requests.readLine()) {
      String[] options = new String[Integer.parseInt(line)];
      for (int i = 0; i < options.length; i++) {
        options[i] = requests.readLine();
      }
      ByteArrayOutputStream messages = new ByteArrayOutputStream();
      int code = options.length == 3 && options[0].equals("--shape")
          ? Shape.check(compiler, options[1], Path.of(options[2]), new PrintStream(messages, true))
          : compiler.run(null, messages, messages, options);
      replies.println(code + " " + messages.size());
      messages.writeTo(replies);
      replies.flush();
    }
  }
}

/** Looks at how code is written, using Java's own parser. Prints one line per problem. */
class Shape extends TreePathScanner<Void, Void> {
  private final String rule;
  private final CompilationUnitTree unit;
  private final Trees trees;
  private final PrintStream out;
  private int problems = 0;

  private Shape(String rule, CompilationUnitTree unit, Trees trees, PrintStream out) {
    this.rule = rule;
    this.unit = unit;
    this.trees = trees;
    this.out = out;
  }

  static int check(JavaCompiler compiler, String rule, Path file, PrintStream out)
      throws IOException {
    var files = compiler.getStandardFileManager(null, null, StandardCharsets.UTF_8);
    JavacTask task = (JavacTask) compiler.getTask(null, files, problem -> { }, List.of(), null,
        files.getJavaFileObjects(file));
    int problems = 0;
    for (CompilationUnitTree unit : task.parse()) {
      Shape shape = new Shape(rule, unit, Trees.instance(task), out);
      shape.scan(unit, null);
      problems += shape.problems;
    }
    return problems == 0 ? 0 : 1;
  }

  private void report(Tree tree, String what) {
    long line = unit.getLineMap().getLineNumber(
        trees.getSourcePositions().getStartPosition(unit, tree));
    out.println("Line " + line + " " + what);
    problems++;
  }

  private void functional(Tree tree, String what) {
    if (rule.equals("functional")) {
      report(tree, what);
    }
  }

  /** Asking for a type is normal inside equals, and nowhere else. */
  private void asksForType(Tree tree, String what) {
    if (!rule.equals("no-type-questions")) {
      return;
    }
    for (var path = getCurrentPath(); path != null; path = path.getParentPath()) {
      if (path.getLeaf() instanceof MethodTree method) {
        if (method.getName().contentEquals("equals")) {
          return;
        }
        break;
      }
    }
    report(tree, what);
  }

  @Override
  public Void visitMethod(MethodTree method, Void none) {
    boolean constructor = method.getReturnType() == null;
    if (!constructor && method.getBody() != null) {
      var body = method.getBody().getStatements();
      if (body.size() != 1 || body.get(0).getKind() != Tree.Kind.RETURN) {
        functional(method, "starts " + method.getName() + ", which is not a single return statement");
      }
    }
    return super.visitMethod(method, none);
  }

  @Override
  public Void visitLambdaExpression(LambdaExpressionTree lambda, Void none) {
    if (lambda.getBodyKind() == LambdaExpressionTree.BodyKind.STATEMENT) {
      functional(lambda, "has a lambda with a { block }");
    }
    return super.visitLambdaExpression(lambda, none);
  }

  @Override
  public Void visitConditionalExpression(ConditionalExpressionTree tree, Void none) {
    functional(tree, "uses ?:");
    return super.visitConditionalExpression(tree, none);
  }

  @Override
  public Void visitSwitchExpression(SwitchExpressionTree tree, Void none) {
    functional(tree, "uses switch");
    return super.visitSwitchExpression(tree, none);
  }

  @Override
  public Void visitTypeCast(TypeCastTree tree, Void none) {
    if (rule.equals("no-casts") && tree.getType().getKind() != Tree.Kind.PRIMITIVE_TYPE) {
      report(tree, "has a cast to " + tree.getType());
    }
    return super.visitTypeCast(tree, none);
  }

  @Override
  public Void visitInstanceOf(InstanceOfTree tree, Void none) {
    asksForType(tree, "uses instanceof");
    return super.visitInstanceOf(tree, none);
  }

  @Override
  public Void visitMethodInvocation(MethodInvocationTree tree, Void none) {
    if (tree.getMethodSelect().toString().matches("(.*\\.)?getClass")) {
      asksForType(tree, "uses getClass");
    }
    return super.visitMethodInvocation(tree, none);
  }
}
