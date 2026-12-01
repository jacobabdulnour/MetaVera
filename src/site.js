// Metavera — site script
// Book buttons go to /book, which records the click in Cloudflare Web Analytics
// and then forwards to Cliniko (see BOOK_PAGE in build.py).
const BOOKING_URL = "/book";

(function () {
  // Mobile menu
  const btn = document.querySelector(".menu-btn");
  const nav = document.getElementById("site-nav");
  if (btn && nav) {
    btn.addEventListener("click", () => {
      const open = nav.classList.toggle("open");
      btn.setAttribute("aria-expanded", String(open));
    });
    nav.querySelectorAll("a").forEach((a) => a.addEventListener("click", () => {
      nav.classList.remove("open");
      btn.setAttribute("aria-expanded", "false");
    }));
  }

  // Booking buttons
  const toast = document.getElementById("toast");
  let toastTimer;
  function showToast(msg) {
    if (!toast) return;
    toast.textContent = msg;
    toast.hidden = false;
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => { toast.hidden = true; }, 3600);
  }
  document.querySelectorAll(".js-book").forEach((a) => {
    if (BOOKING_URL) {
      a.href = BOOKING_URL;
      a.target = "_blank";
      a.rel = "noopener";
    } else {
      a.addEventListener("click", (e) => {
        e.preventDefault();
        showToast("Draft: this button will open your Halaxy booking page in a new tab.");
      });
    }
  });

  // BMI calculator (metric)
  const form = document.getElementById("bmi-form");
  if (form) {
    const out = document.getElementById("bmi-value");
    const note = document.getElementById("bmi-note");
    form.addEventListener("submit", (e) => {
      e.preventDefault();
      const kg = parseFloat(document.getElementById("bmi-weight").value);
      const cm = parseFloat(document.getElementById("bmi-height").value);
      if (!(kg > 20 && kg < 400) || !(cm > 100 && cm < 250)) {
        out.textContent = "–";
        note.textContent = "Enter your weight in kilograms (e.g. 92) and height in centimetres (e.g. 170).";
        return;
      }
      const bmi = kg / Math.pow(cm / 100, 2);
      out.textContent = bmi.toFixed(1);
      if (bmi >= 30) {
        note.textContent = "Medical weight management is usually considered from a BMI of 30. BMI is a rough guide only, and your doctor will look at the whole picture.";
      } else if (bmi >= 27) {
        note.textContent = "From a BMI of 27, medical weight management is usually considered if you also have a weight-related condition, such as type 2 diabetes, high blood pressure or sleep apnoea. Your doctor will talk this through with you.";
      } else if (bmi >= 18.5) {
        note.textContent = "At this BMI, medical weight management usually isn't recommended. Your GP is a good first stop for general health advice.";
      } else {
        note.textContent = "This BMI is below the healthy range. If you're worried about your eating or weight, the Butterfly National Helpline (1800 33 4673) offers free, confidential support.";
      }
    });
  }
})();
