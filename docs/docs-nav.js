(function () {
  "use strict";
  document.querySelectorAll(".docs-menu a").forEach(function (link) {
    link.addEventListener("click", function () {
      var menu = link.closest("details");
      if (menu) menu.open = false;
    });
  });
})();