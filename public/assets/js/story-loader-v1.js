/* Lazy loader for the scroll-driven 3D tour: Three.js and the plot data download only when the section is near the viewport. */
(function () {
  var root = document.getElementById("tour-3d"); if (!root) return; var started = false;
  function go() {
    if (started) return; started = true;
    import("/assets/js/story-3d-v1.js").then(function (m) { return m.mount(root); }).catch(function (e) { root.classList.add("story-nogl"); if (window.console) console.warn("3D tour unavailable", e); });
  }
  if ("IntersectionObserver" in window) { var io = new IntersectionObserver(function (e) { if (e[0].isIntersecting) { io.disconnect(); go(); } }, { rootMargin: "900px" }); io.observe(root); } else go();
})();
