/* ============================================================
   Egypt By Mosta - site script
   ============================================================ */

const year = document.getElementById("year");

if (year) {
  year.textContent = new Date().getFullYear();
}

/* ============================================================
   Latest from Instagram
   ------------------------------------------------------------
   Posts come from a free Behold JSON feed. Paste the feed URL
   between the quotes below and the section updates itself.
   While it is empty, the three static photos already in
   index.html stay in place.
   ============================================================ */

const INSTAGRAM_FEED_URL = "https://feeds.behold.so/1rXG6tYCabKw8oo6oYJo";

const INSTAGRAM_PROFILE = "https://www.instagram.com/egyptbymosta/";
const INSTAGRAM_MAX_POSTS = 6;
const INSTAGRAM_TIMEOUT_MS = 8000;
const INSTAGRAM_STATUS = "Follow @egyptbymosta for the newest photos.";

const instagramGrid = document.getElementById("instagram-grid");
const instagramStatus = document.getElementById("instagram-status");
const instagramFallbackHTML = instagramGrid ? instagramGrid.innerHTML : "";

function setInstagramStatus(message) {
  if (instagramStatus) {
    instagramStatus.textContent = message;
  }
}

function restoreInstagramFallback() {
  if (!instagramGrid) {
    return;
  }

  instagramGrid.innerHTML = instagramFallbackHTML;
  setInstagramStatus(INSTAGRAM_STATUS);
}

/* The middle image size Behold serves is sharp on a card and still light. */
function instagramImageUrl(post) {
  const sizes = post && post.sizes ? post.sizes : {};
  const order = ["medium", "large", "small", "full"];

  for (let i = 0; i < order.length; i++) {
    const size = sizes[order[i]];
    if (size && size.mediaUrl) {
      return size.mediaUrl;
    }
  }

  return (post && (post.thumbnailUrl || post.mediaUrl)) || "";
}

function instagramCaptionText(post) {
  const raw = (post.prunedCaption || post.caption || "").replace(/\s+/g, " ").trim();

  if (!raw) {
    return "";
  }

  return raw.length > 110 ? raw.slice(0, 107).trimEnd() + "..." : raw;
}

function instagramBadgeText(post) {
  if (post.isReel || post.mediaType === "VIDEO") {
    return "\u25B6";
  }

  if (post.mediaType === "CAROUSEL_ALBUM") {
    return "\u25A4";
  }

  return "";
}

function instagramCard(post) {
  const link = document.createElement("a");
  link.className = "instagram-card";
  link.href = post.permalink || INSTAGRAM_PROFILE;
  link.target = "_blank";
  link.rel = "noopener noreferrer";

  const image = document.createElement("img");
  image.src = instagramImageUrl(post);
  /* The caption under the photo already names it, so the image itself is
     decorative and does not repeat the same words to a screen reader. */
  image.alt = "";
  image.loading = "lazy";
  image.decoding = "async";
  link.appendChild(image);

  const badgeText = instagramBadgeText(post);
  if (badgeText) {
    const badge = document.createElement("span");
    badge.className = "instagram-badge";
    badge.setAttribute("aria-hidden", "true");
    badge.textContent = badgeText;
    link.appendChild(badge);
  }

  const caption = instagramCaptionText(post);
  if (caption) {
    const captionEl = document.createElement("span");
    captionEl.className = "instagram-caption";
    captionEl.textContent = caption;
    link.appendChild(captionEl);
  }

  return link;
}

function renderInstagramPosts(posts) {
  if (!instagramGrid) {
    return false;
  }

  const usable = posts
    .filter(function (post) { return instagramImageUrl(post); })
    .slice(0, INSTAGRAM_MAX_POSTS);

  if (!usable.length) {
    return false;
  }

  instagramGrid.innerHTML = "";

  let stillShowing = usable.length;

  usable.forEach(function (post) {
    const card = instagramCard(post);
    const image = card.querySelector("img");

    /* A deleted post or a broken image should not leave an empty box. */
    image.addEventListener("error", function () {
      card.remove();
      stillShowing -= 1;
      if (stillShowing <= 0) {
        restoreInstagramFallback();
      }
    });

    instagramGrid.appendChild(card);
  });

  return true;
}

async function loadInstagramFeed() {
  if (!instagramGrid) {
    return;
  }

  if (!INSTAGRAM_FEED_URL) {
    setInstagramStatus(INSTAGRAM_STATUS);
    return;
  }

  const controller = new AbortController();
  const timer = setTimeout(function () { controller.abort(); }, INSTAGRAM_TIMEOUT_MS);

  try {
    const response = await fetch(INSTAGRAM_FEED_URL, {
      signal: controller.signal,
      headers: { Accept: "application/json" }
    });

    if (!response.ok) {
      throw new Error("Feed responded " + response.status);
    }

    const data = await response.json();
    const posts = Array.isArray(data) ? data : (data && data.posts) || [];

    if (!renderInstagramPosts(posts)) {
      throw new Error("Feed had no usable posts");
    }

    setInstagramStatus("");
  } catch (error) {
    restoreInstagramFallback();
    if (window.console && console.warn) {
      console.warn("Instagram feed unavailable:", error.message);
    }
  } finally {
    clearTimeout(timer);
  }
}

loadInstagramFeed();

/* ---- WhatsApp forms -------------------------------------------------------
   Neither form has a server behind it. Both build the message here and open
   WhatsApp with it written out, so the visitor still chooses to send it.
   The message itself is in English, because it is going to Mosta. */

const MOSTA_WHATSAPP = "201004280294";

function openWhatsApp(text) {
  const url = "https://wa.me/" + MOSTA_WHATSAPP + "?text=" + encodeURIComponent(text);
  const win = window.open(url, "_blank", "noopener");
  if (!win) window.location.href = url;
}

function prettyDate(value) {
  if (!value) return "";
  const d = new Date(value + "T12:00:00");
  if (isNaN(d)) return value;
  return d.toLocaleDateString("en-GB", { day: "numeric", month: "long", year: "numeric" });
}

const tripForm = document.getElementById("trip-form");
if (tripForm) {
  tripForm.addEventListener("submit", function (event) {
    event.preventDefault();
    const from = prettyDate(tripForm.querySelector("#trip-from").value);
    const to = prettyDate(tripForm.querySelector("#trip-to").value);
    const people = (tripForm.querySelector("#trip-people").value || "").trim();
    const budgetField = tripForm.querySelector("#trip-budget");
    const budget = budgetField.options[budgetField.selectedIndex].value;
    const interests = Array.from(tripForm.querySelectorAll('input[name="trip-interest"]:checked')).map(function (box) { return box.value; });

    let dates = "flexible";
    if (from && to) dates = from + " to " + to;
    else if (from) dates = "from " + from;
    else if (to) dates = "until " + to;

    const lines = [
      "Hello Mostafa, I would like help planning a trip to Egypt.",
      "Dates: " + dates,
      "People: " + (people || "not sure yet"),
      "Budget per person: " + budget,
      "Interests: " + (interests.length ? interests.join(", ") : "still deciding")
    ];
    openWhatsApp(lines.join("\n"));
    const status = document.getElementById("trip-status");
    if (status) status.textContent = "WhatsApp is opening with your answers written in. Press send there.";
  });
}

const contactForm = document.getElementById("contact-form");
if (contactForm) {
  contactForm.addEventListener("submit", function (event) {
    event.preventDefault();
    const name = (contactForm.querySelector("#contact-name").value || "").trim();
    const email = (contactForm.querySelector("#contact-email").value || "").trim();
    const message = (contactForm.querySelector("#contact-message").value || "").trim();
    const lines = [
      "Hello Mostafa, my name is " + (name || "-") + ".",
      email ? "My email is " + email + "." : "",
      "",
      message
    ].filter(function (line, index) { return line !== "" || index === 2; });
    openWhatsApp(lines.join("\n"));
    const status = document.getElementById("form-status");
    if (status) status.textContent = "WhatsApp is opening with your message written in. Press send there.";
  });
}
