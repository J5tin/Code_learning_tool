const recentViews = [1932, 2300, 453, 5222, 6733, 7402, 8334];

function mean(views) {
  let total = 0;
  for (let i = 0; i < views.length; i++) {
    total += views[i];
  }
  return total / views.length;
}

function median(views) {
  const sorted = [...views].sort(function (a, b) { return a - b; });
  return sorted[Math.floor(sorted.length / 2)];
}

console.log("Mean:", mean(recentViews));
console.log("Median:", median(recentViews));
