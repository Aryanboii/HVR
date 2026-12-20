/* Development tracker: the cards are static HTML (works without JS). This reads development-progress.json and
   updates each card's stage (Planned > Started > Building > Done) and an optional verified percentage. */
(function () {
  var box = document.getElementById("dtk"); if (!box || !window.fetch) return;
  var names = ["Planned", "Started", "Building", "Done"], lab = { started: "Work started", "in-progress": "In progress", done: "Completed" };
  fetch("/assets/data/development-progress.json", { cache: "no-cache" }).then(function (r) { return r.json(); }).then(function (d) {
    d.items.forEach(function (i) {
      var card = box.querySelector('[data-k="' + i.icon + '"]'); if (!card) return;
      var has = typeof i.percent === "number" && i.percent >= 0 && i.percent <= 100;
      var done = i.status === "done" || (has && i.percent === 100);
      var stage = done ? 4 : (i.status === "in-progress" || (has && i.percent > 0)) ? 3 : 2;
      var st = card.querySelector(".st"), stp = card.querySelector(".stp");
      if (st) { st.textContent = (has ? i.percent + "% · " : "") + lab[done ? "done" : (stage === 3 ? "in-progress" : "started")]; st.classList.toggle("done", done); }
      if (stp) { stp.setAttribute("data-s", stage); stp.setAttribute("aria-label", "Stage " + stage + " of 4: " + names[stage - 1]);
        [].forEach.call(stp.children, function (li, n) { li.className = (n < stage ? "on" : "") + (n === stage - 1 ? " cur" : ""); }); }
    });
    if (d.updated) { var u = new Date(d.updated + "T00:00:00"); if (!isNaN(u)) [].forEach.call(document.querySelectorAll(".dt-up"), function (e) { e.textContent = u.toLocaleDateString("en-IN", { day: "numeric", month: "short", year: "numeric" }); }); }
  }).catch(function () {});
})();
