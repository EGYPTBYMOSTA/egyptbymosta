// Egypt By Mosta - shared site script

// Footer year
const year = document.getElementById("year");

if (year) {
  year.textContent = new Date().getFullYear();
}

// Contact form -> WhatsApp
// The site is static (Cloudflare Pages, no server), so the message is handed to
// WhatsApp with the visitor's name, email and text already written out.
const WHATSAPP_NUMBER = "201004280294";
const contactForm = document.getElementById("contact-form");

if (contactForm) {
  const status = document.getElementById("form-status");

  const setStatus = (text, isError) => {
    if (!status) return;
    status.textContent = text;
    status.classList.toggle("is-error", Boolean(isError));
  };

  contactForm.addEventListener("submit", function (event) {
    event.preventDefault();

    const name = document.getElementById("contact-name").value.trim();
    const email = document.getElementById("contact-email").value.trim();
    const message = document.getElementById("contact-message").value.trim();

    const text =
      "Hello Mosta!\n\n" +
      "Name: " + name + "\n" +
      "Email: " + email + "\n\n" +
      "Message:\n" + message;

    const whatsappURL =
      "https://wa.me/" + WHATSAPP_NUMBER + "?text=" + encodeURIComponent(text);

    setStatus("Opening WhatsApp with your message...");

    // A blocked popup returns null; fall back to opening WhatsApp in this tab
    // so a message is never silently lost.
    const opened = window.open(whatsappURL, "_blank");

    if (opened) {
      opened.opener = null;
      setStatus("WhatsApp opened in a new tab. Press send there to reach Mosta.");
      return;
    }

    window.location.href = whatsappURL;
  });
}
