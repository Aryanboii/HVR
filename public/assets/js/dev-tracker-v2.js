/* Development tracker: static HTML works without JS; upgrades bars when development-progress.json has verified percentages. */
(function () {
  var box = document.getElementById("dtk"); if (!box || !window.fetch) return;
  fetch("/assets/data/development-progress.json", { cache: "no-cache" }).then(function (r) { return r.json(); }).then(function (d) {
    var esc = function (s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); };
    var lab = { started: "Work started", "in-progress": "In progress", done: "Completed" };
    box.innerHTML = d.items.map(function (i) {
      var has = typeof i.percent === "number" && i.percent >= 0 && i.percent <= 100, done = i.status === "done" || (has && i.percent === 100);
      var st = done ? "done" : (lab[i.status] ? i.status : "started");
      var bar = has ? '<div class="hz" style="--p:' + i.percent + '%" role="progressbar" aria-valuemin="0" aria-valuemax="100" aria-valuenow="' + i.percent + '" aria-label="' + esc(i.name) + ' progress"><i></i><span class="pc">' + i.percent + '%</span></div>' : '<div class="hz ind" role="progressbar" aria-label="' + esc(i.name) + ' work in progress"><i></i></div>';
      return '<article class="dk"><div class="top"><h3>' + esc(i.name) + '</h3><span class="st' + (done ? " done" : "") + '">' + lab[st] + "</span></div><p>" + esc(i.note || "") + "</p>" + bar + "</article>";
    }).join("");
    if (d.updated) { var u = new Date(d.updated + "T00:00:00"), el = document.querySelectorAll(".dt-up"); if (!isNaN(u)) el.forEach(function (e) { e.textContent = u.toLocaleDateString("en-IN", { day: "numeric", month: "short", year: "numeric" }); }); }
  }).catch(function () {});
})();
