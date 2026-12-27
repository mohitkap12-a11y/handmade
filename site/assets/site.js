// Handmade site: copy buttons, the marked-up page and the before/after delete demo.
// The page works without this file; it only adds interaction.
(function () {
  "use strict";

  // ---------- Copy buttons ----------
  function copyText(text) {
    if (navigator.clipboard && window.isSecureContext) {
      return navigator.clipboard.writeText(text);
    }
    return new Promise(function (resolve, reject) {
      var ta = document.createElement("textarea");
      ta.value = text;
      ta.setAttribute("readonly", "");
      ta.style.position = "absolute";
      ta.style.left = "-9999px";
      document.body.appendChild(ta);
      ta.select();
      try { document.execCommand("copy") ? resolve() : reject(new Error("copy failed")); }
      catch (e) { reject(e); }
      finally { document.body.removeChild(ta); }
    });
  }

  var isMac = /Mac|iPhone|iPad/.test(navigator.platform || navigator.userAgent);
  var copyKey = isMac ? "⌘C" : "Ctrl+C";
  var copyStatus = document.querySelector("[data-copy-status]");
  function announce(text) {
    if (!copyStatus) return;
    copyStatus.textContent = "";
    setTimeout(function () { copyStatus.textContent = text; }, 50);
  }

  document.querySelectorAll("button.copy").forEach(function (btn) {
    var timer;
    btn.addEventListener("click", function () {
      clearTimeout(timer);
      copyText(btn.getAttribute("data-copy"))
        .then(function () {
          btn.textContent = "Copied"; btn.dataset.state = "done";
          announce("Copied to clipboard.");
        })
        .catch(function () {
          btn.textContent = "Press " + copyKey; btn.dataset.state = "failed"; selectCode(btn);
          announce("Couldn’t copy automatically. The text is selected: press " + copyKey + ".");
        })
        .finally(function () {
          timer = setTimeout(function () { btn.textContent = "Copy"; delete btn.dataset.state; }, 1500);
        });
    });
  });

  function selectCode(btn) {
    var code = btn.parentElement.querySelector("code");
    if (!code) return;
    var range = document.createRange();
    range.selectNodeContents(code);
    var sel = window.getSelection();
    sel.removeAllRanges();
    sel.addRange(range);
  }

  // ---------- The marked-up page: fix one problem, or all five ----------
  var marked = document.getElementById("marked");
  if (marked) {
    var fixes = [].slice.call(marked.querySelectorAll("[data-fix]"));
    var allBtn = marked.querySelector("[data-fix-all]");
    var fixStatus = marked.querySelector("[data-fix-status]");
    var set = function (li, done) {
      var part = marked.querySelector('[data-part="' + li.dataset.fix + '"]');
      [li, part].forEach(function (n) { if (done) n.dataset.done = ""; else delete n.dataset.done; });
      var b = li.querySelector("button");
      b.textContent = done ? "Undo" : "Fix";
      b.setAttribute("aria-label", (done ? "Undo fix " : "Fix ") + li.dataset.fix + ": " + li.querySelector(".said").textContent);
    };
    var tell = function () {
      var left = fixes.filter(function (li) { return !("done" in li.dataset); }).length;
      fixStatus.textContent = left ? left + (left === 1 ? " problem" : " problems") : "All fixed. Now it could only be this shop.";
      allBtn.textContent = left ? (left === fixes.length ? "Fix all five" : "Fix the rest") : "Put them back";
      return left;
    };
    fixes.forEach(function (li) {
      var b = document.createElement("button");
      b.type = "button"; b.className = "btn";
      li.appendChild(b);
      set(li, false);
      b.addEventListener("click", function () { set(li, !("done" in li.dataset)); tell(); });
    });
    allBtn.hidden = false;
    allBtn.addEventListener("click", function () {
      var fix = fixes.some(function (li) { return !("done" in li.dataset); });
      fixes.forEach(function (li) { set(li, fix); });
      tell();
    });
    tell();
  }

  // ---------- Demo ----------
  var ITEMS = [
    { id: 1, text: "Invoice #4471", meta: "Mail, 2 min ago" },
    { id: 2, text: "git rebase -i HEAD~3", meta: "Terminal, 14 min ago" },
    { id: 3, text: "Thursday, 4:30 pm", meta: "Messages, 1 hr ago" },
    { id: 4, text: "apple.com/design", meta: "Safari, yesterday" }
  ];
  var reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)");

  function el(tag, cls, text) {
    var n = document.createElement(tag);
    if (cls) n.className = cls;
    if (text != null) n.textContent = text;
    return n;
  }

  function rowNode(item) {
    var li = el("li", "row");
    li.dataset.id = item.id;
    var txt = el("span", "row-text", item.text);
    txt.appendChild(el("small", null, item.meta));
    var btn = el("button", null, "Delete");
    btn.type = "button";
    btn.setAttribute("aria-label", "Delete " + item.text);
    li.appendChild(txt);
    li.appendChild(btn);
    return li;
  }

  // Before: what an agent ships with no rules.
  function setupBefore(pane) {
    var list = pane.querySelector("[data-list]");
    var status = pane.querySelector("[data-status]");
    function render() {
      list.innerHTML = "";
      status.textContent = "";
      ITEMS.forEach(function (it) { list.appendChild(rowNode(it)); });
    }
    list.addEventListener("click", function (e) {
      var btn = e.target.closest("button");
      if (!btn) return;
      var li = btn.closest(".row");
      // No pending state, no disabled button, no feedback: the "hang".
      setTimeout(function () {
        li.classList.add("is-gone");
        status.textContent = "";
      }, 1600);
    });
    render();
    return render;
  }

  // After: optimistic removal, selection moves on, Undo toast + ⌘Z.
  function setupAfter(pane) {
    var list = pane.querySelector("[data-list]");
    var toast = pane.querySelector("[data-toast]");
    var items = [];
    var undoStack = [];
    var toastTimer;

    function render(focusId) {
      list.innerHTML = "";
      if (!items.length) {
        var empty = el("li", "empty", "No items left. Copy something and it appears here.");
        empty.tabIndex = -1;
        list.appendChild(empty);
        return;
      }
      items.forEach(function (it) {
        var node = rowNode(it);
        if (it.id === focusId) node.classList.add("is-selected");
        list.appendChild(node);
      });
    }

    // The toast waits while someone is reading it or has focus in it.
    var toastHold = false;
    var toastDelay = 0;
    function scheduleHide(ms) {
      clearTimeout(toastTimer);
      toastDelay = ms;
      if (!toastHold) toastTimer = setTimeout(hideToast, ms);
    }
    function hold(on) {
      toastHold = on;
      if (on) clearTimeout(toastTimer);
      else if (!toast.hidden) toastTimer = setTimeout(hideToast, Math.min(toastDelay, 3000));
    }
    toast.addEventListener("mouseenter", function () { hold(true); });
    toast.addEventListener("mouseleave", function () { hold(toast.contains(document.activeElement)); });
    toast.addEventListener("focusin", function () { hold(true); });
    toast.addEventListener("focusout", function (e) { if (!toast.contains(e.relatedTarget)) hold(false); });

    function showToast(item) {
      toast.hidden = false;
      toast.innerHTML = "";
      var msg = el("span", null, "Deleted “" + truncate(item.text, 26) + "”");
      var undo = el("button", null, "Undo");
      undo.type = "button";
      undo.addEventListener("click", function () { doUndo(true); });
      toast.appendChild(msg);
      toast.appendChild(undo);
      scheduleHide(6000);
      return undo;
    }
    // Never let focus fall back to the top of the page: park it on the list.
    function parkFocus() {
      var target = list.querySelector(".is-selected button") || list.querySelector("button") || list.querySelector(".empty");
      if (target) target.focus();
    }
    function hideToast() {
      var hadFocus = toast.contains(document.activeElement);
      toastHold = false;
      toast.hidden = true;
      toast.innerHTML = "";
      if (hadFocus) parkFocus();
    }

    function remove(id) {
      var index = items.findIndex(function (it) { return it.id === id; });
      if (index < 0) return;
      var item = items[index];
      var node = list.querySelector('[data-id="' + id + '"]');
      var nextItem = items[index + 1] || items[index - 1];
      var hadFocus = pane.contains(document.activeElement);

      function finish() {
        items.splice(index, 1);
        undoStack.push({ item: item, index: index });
        render(nextItem && nextItem.id);
        var undoBtn = showToast(item);
        var focusBtn = nextItem && list.querySelector('[data-id="' + nextItem.id + '"] button');
        if (hadFocus) (focusBtn || undoBtn).focus();
      }
      if (node && !reduceMotion.matches) {
        node.querySelector("button").disabled = true;
        node.classList.add("is-leaving");
        node.addEventListener("animationend", finish, { once: true });
      } else {
        finish();
      }
    }

    function doUndo(fromButton) {
      var last = undoStack.pop();
      if (!last) return;
      items.splice(Math.min(last.index, items.length), 0, last.item);
      render(last.item.id);
      var btn = list.querySelector('[data-id="' + last.item.id + '"] button');
      if (btn && fromButton) btn.focus();
      toast.innerHTML = "";
      toast.hidden = false;
      toast.textContent = "Restored “" + truncate(last.item.text, 26) + "”";
      scheduleHide(2500);
    }

    list.addEventListener("click", function (e) {
      var btn = e.target.closest("button");
      if (!btn || btn.disabled) return;
      remove(Number(btn.closest(".row").dataset.id));
    });

    document.addEventListener("keydown", function (e) {
      var mod = isMac ? e.metaKey : e.ctrlKey;
      if (!mod || e.shiftKey || e.altKey || e.key.toLowerCase() !== "z") return;
      var t = e.target;
      if (t && (t.isContentEditable || /^(INPUT|TEXTAREA|SELECT)$/.test(t.tagName))) return;
      if (!undoStack.length) return;
      e.preventDefault();
      doUndo(false);
    });

    function reset() {
      items = ITEMS.slice();
      undoStack = [];
      hideToast();
      render();
    }
    reset();
    return reset;
  }

  function truncate(s, n) { return s.length > n ? s.slice(0, n - 1) + "…" : s; }

  var before = document.querySelector('.pane[data-variant="before"]');
  var after = document.querySelector('.pane[data-variant="after"]');
  if (before && after) {
    var resetBefore = setupBefore(before);
    var resetAfter = setupAfter(after);
    var resetBtn = document.querySelector("[data-reset]");
    if (resetBtn) {
      resetBtn.hidden = false;
      resetBtn.addEventListener("click", function () { resetBefore(); resetAfter(); });
    }
  }
})();
