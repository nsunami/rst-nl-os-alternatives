/* Progressive enhancement for the RST-NL summary site.
   Everything works without JavaScript: the swaps are plain HTML cards and
   the filter is an optional convenience. */

(function () {
  "use strict";

  var filter = document.getElementById("swap-filter");
  var count = document.getElementById("swap-count");
  var cards = Array.prototype.slice.call(document.querySelectorAll(".swap-card"));
  var categories = Array.prototype.slice.call(document.querySelectorAll(".swap-category"));

  if (cards.length) {
    var total = cards.length;

    var applyFilter = function () {
      var query = filter ? filter.value.trim().toLowerCase() : "";
      var visible = 0;

      cards.forEach(function (card) {
        var hit = !query || card.textContent.toLowerCase().indexOf(query) !== -1;
        card.hidden = !hit;
        if (hit) visible += 1;
      });

      categories.forEach(function (category) {
        var categoryCards = category.querySelectorAll(".swap-card");
        var shown = 0;
        categoryCards.forEach(function (card) {
          if (!card.hidden) shown += 1;
        });
        category.hidden = shown === 0;

        var categoryCount = category.querySelector(".cat-count");
        if (categoryCount) {
          var categoryTotal = categoryCards.length;
          categoryCount.textContent = query
            ? shown + " / " + categoryTotal + " " + (categoryTotal === 1 ? "swap" : "swaps")
            : categoryTotal + " " + (categoryTotal === 1 ? "swap" : "swaps");
        }
      });

      if (count) {
        count.textContent = query
          ? "Showing " + visible + " of " + total + " swaps"
          : "Showing all " + total + " swaps";
      }
    };

    if (filter) {
      filter.addEventListener("input", applyFilter);
      filter.addEventListener("search", applyFilter);
    }
  }

  /* Copy citation buttons */
  document.querySelectorAll("[data-copy]").forEach(function (button) {
    button.addEventListener("click", function () {
      var text = button.getAttribute("data-copy") || "";
      var original = button.textContent;

      var done = function () {
        button.textContent = "Copied";
        window.setTimeout(function () {
          button.textContent = original;
        }, 1800);
      };

      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(text).then(done).catch(function () {
          button.textContent = "Copy failed";
        });
      } else {
        var area = document.createElement("textarea");
        area.value = text;
        area.setAttribute("readonly", "");
        area.style.position = "absolute";
        area.style.left = "-9999px";
        document.body.appendChild(area);
        area.select();
        try {
          document.execCommand("copy");
          done();
        } catch (error) {
          button.textContent = "Copy failed";
        }
        document.body.removeChild(area);
      }
    });
  });

  /* Print: open every remaining <details> (the definitions section). */
  var openState = [];

  window.addEventListener("beforeprint", function () {
    openState = Array.prototype.map.call(document.querySelectorAll("details"), function (detail) {
      return detail.open;
    });
    document.querySelectorAll("details").forEach(function (detail) {
      detail.open = true;
    });
  });

  window.addEventListener("afterprint", function () {
    document.querySelectorAll("details").forEach(function (detail, index) {
      if (index < openState.length) detail.open = openState[index];
    });
  });
})();
