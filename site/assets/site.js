// Copy buttons on the docs pages. Every command can also be selected by hand.
(function () {
  "use strict";
  var say = document.querySelector("[data-copy-status]");
  document.querySelectorAll("button.copy[data-copy]").forEach(function (b) {
    b.addEventListener("click", function () {
      var p = navigator.clipboard ? navigator.clipboard.writeText(b.dataset.copy) : Promise.reject(new Error("no clipboard"));
      p.then(function () { b.textContent = "Copied"; say.textContent = "Copied to the clipboard."; },
        function () {
          getSelection().selectAllChildren(b.parentElement.querySelector("code"));
          b.textContent = "Selected"; say.textContent = "Couldn’t copy. The command is selected: press Command C or Control C.";
        })
        .then(function () { setTimeout(function () { b.textContent = "Copy"; say.textContent = ""; }, 2500); });
    });
  });
})();
