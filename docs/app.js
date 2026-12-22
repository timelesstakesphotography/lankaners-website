// Today's hours (London time) and highlight the hours table
(function () {
  var hours = [["11:00","21:00"],["11:00","21:00"],["11:00","21:00"],["11:00","21:00"],["11:00","22:00"],["11:00","22:00"],["11:00","22:00"]];
  var parts = new Intl.DateTimeFormat("en-GB", { timeZone: "Europe/London", weekday: "short", month: "numeric", day: "numeric" }).formatToParts(new Date());
  var get = function (t) { return (parts.find(function (p) { return p.type === t; }) || {}).value; };
  var idx = ["Mon","Tue","Wed","Thu","Fri","Sat","Sun"].indexOf(get("weekday"));
  if (idx < 0) return;
  var m = +get("month"), d = +get("day");
  var festive = (m === 12 && d >= 24) || (m === 1 && d <= 2);
  var el = document.getElementById("today");
  el.textContent = festive ? "Festive hours may change. Check our Instagram." : "Open today " + hours[idx][0] + " to " + hours[idx][1];
  el.hidden = false;
  var row = document.querySelector('.hours tr[data-day="' + idx + '"]');
  if (row) row.classList.add("is-today");
})();

// Map loads only when tapped
document.getElementById("map-btn").addEventListener("click", function () {
  var f = document.createElement("iframe");
  f.title = "Map showing Lankaners, 96 Red Lion Road, Tolworth";
  f.loading = "lazy";
  f.referrerPolicy = "no-referrer-when-downgrade";
  f.src = "https://www.google.com/maps?q=Lankaners,+96+Red+Lion+Road,+Tolworth,+KT6+7QN&output=embed";
  document.getElementById("map").replaceChildren(f);
});

// Highlight the menu chip for the section in view
(function () {
  var chips = document.querySelectorAll(".chips a");
  if (!("IntersectionObserver" in window)) return;
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (en) {
      if (!en.isIntersecting) return;
      chips.forEach(function (c) {
        var on = c.dataset.target === en.target.id;
        c.setAttribute("aria-current", on ? "true" : "false");
        if (on) { var bar = c.parentNode; bar.scrollTo({ left: c.offsetLeft - bar.clientWidth / 2 + c.offsetWidth / 2, behavior: "smooth" }); }
      });
    });
  }, { rootMargin: "-80px 0px -65% 0px" });
  document.querySelectorAll(".menu-sec").forEach(function (s) { io.observe(s); });
})();
