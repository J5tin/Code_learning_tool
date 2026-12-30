"""Runs SQL on a fresh database in memory and prints the results as JSON."""
import json
import sqlite3
import sys

request = json.load(sys.stdin)
database = sqlite3.connect(":memory:")
database.executescript(request["setup"])
READING = {sqlite3.SQLITE_SELECT, sqlite3.SQLITE_READ, sqlite3.SQLITE_FUNCTION, sqlite3.SQLITE_RECURSIVE}


def allow(action, *_):
    """No files on the real disk, and no changes when the task only reads."""
    if action in (sqlite3.SQLITE_ATTACH, sqlite3.SQLITE_DETACH):
        return sqlite3.SQLITE_DENY
    return sqlite3.SQLITE_OK if request["writes"] or action in READING else sqlite3.SQLITE_DENY


database.set_authorizer(allow)
answer = {"results": [], "state": [], "error": ""}


def ask(statement):
    cursor = database.execute(statement)
    if cursor.description is None:
        return None
    return {"columns": [column[0] for column in cursor.description], "rows": cursor.fetchall()}


def split(text):
    """One statement at a time; a ; inside quotes or a comment does not end one."""
    statement = ""
    for piece in text.split(";"):
        statement += piece + ";"
        if sqlite3.complete_statement(statement):
            yield statement
            statement = ""
    if statement.strip(" \n;"):
        yield statement[:-1]


for statement in split(request["statements"]):
    try:
        result = ask(statement)
    except sqlite3.Error as error:
        reason = "This task only reads the tables." if str(error) == "not authorized" else error
        answer["error"] = f"{statement.strip()}\n\n{reason}"
        break
    if result:
        answer["results"].append(result)
for query in request["state"]:
    try:
        answer["state"].append(ask(query))
    except sqlite3.Error as error:
        answer["state"].append(str(error))
print(json.dumps(answer, default=str))
