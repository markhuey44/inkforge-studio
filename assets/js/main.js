(function () {
  "use strict";
  var DATA = window.INKFORGE_DATA || { projects: [], articles: [] };
  try { var savedProjects = JSON.parse(localStorage.getItem("inkforge_admin_projects_v1") || "null"); if (Array.isArray(savedProjects)) { DATA.projects = savedProjects; } } catch (e) {}

  /* ---------- Mobile menu ---------- */
  var menuBtn = document.getElementById("menuBtn");
  var mobileMenu = document.getElementById("mobileMenu");
  if (menuBtn && mobileMenu) {
    menuBtn.addEventListener("click", function () {
      var open = mobileMenu.classList.toggle("open");
      menuBtn.setAttribute("aria-expanded", open ? "true" : "false");
    });
    mobileMenu.addEventListener("click", function (e) {
      if (e.target.closest("a")) { mobileMenu.classList.remove("open"); menuBtn.setAttribute("aria-expanded", "false"); }
    });
  }

  /* ---------- Active nav ---------- */
  var page = location.pathname.split("/").pop() || "index.html";
  document.querySelectorAll("[data-nav]").forEach(function (a) {
    if (a.getAttribute("data-nav") === page) a.classList.add("active");
  });

  /* ---------- Reveal on scroll ---------- */
  var revealEls = document.querySelectorAll(".reveal");
  if ("IntersectionObserver" in window && revealEls.length) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add("in"); io.unobserve(en.target); } });
    }, { threshold: 0.12 });
    revealEls.forEach(function (el) { io.observe(el); });
  } else {
    revealEls.forEach(function (el) { el.classList.add("in"); });
  }

  /* ---------- FAQ accordion (works for dynamically added items too) ---------- */
  document.addEventListener("click", function (e) {
    var btn = e.target.closest(".faq-q");
    if (!btn) return;
    var item = btn.closest(".faq-item");
    var panel = item.querySelector(".faq-a");
    var wasOpen = item.classList.contains("open");
    var scope = item.closest("[data-accordion]") || document;
    scope.querySelectorAll(".faq-item.open").forEach(function (other) {
      other.classList.remove("open");
      other.querySelector(".faq-q").setAttribute("aria-expanded", "false");
      other.querySelector(".faq-a").style.maxHeight = "0px";
    });
    if (!wasOpen) {
      item.classList.add("open");
      btn.setAttribute("aria-expanded", "true");
      panel.style.maxHeight = panel.scrollHeight + "px";
    }
  });

  /* ---------- Book cover markup ---------- */
  function coverHTML(p) {
    if (p.coverImageUrl) {
      return '<div class="book-cover has-image ' + p.coverClass + '"><img class="cover-img" src="' + p.coverImageUrl + '" alt=""></div>';
    }
    return '<div class="book-cover ' + p.coverClass + '">' +
      '<div class="cover-top">' + p.coverTop + '</div>' +
      '<div><div class="cover-title">' + p.coverTitle + '</div></div>' +
      '<div class="cover-bottom">Inkforge Studio · Concept</div></div>';
  }
  function projectCard(p) {
    return '<article class="book-card"><a href="portfolio-project.html?project=' + p.slug + '" aria-label="View project: ' + p.title + '">' +
      coverHTML(p) + '</a><div class="book-meta"><div class="genre">' + p.genreLabel + '</div>' +
      '<h3><a href="portfolio-project.html?project=' + p.slug + '">' + p.title + '</a></h3><p>' + p.short + '</p>' +
      '<span class="concept-tag">' + p.status + '</span></div></article>';
  }

  /* ---------- Featured portfolio on the home page ---------- */
  var renderFeatured = function () {
    var featured = document.getElementById("featuredGrid");
    if (featured) {
      var picks = ["stillwater-grace", "milo-finds-the-moon", "poems-for-the-quiet-hours"];
      featured.innerHTML = DATA.projects.filter(function (p) { return picks.indexOf(p.slug) > -1; }).map(projectCard).join("");
    }
  };
  renderFeatured();

  /* ---------- Portfolio page: filters + search ---------- */
  var portfolioRender = null;
  var grid = document.getElementById("portfolioGrid");
  if (grid) {
    var currentFilter = "all", query = "";
    var noResults = document.getElementById("noResults");
    var countEl = document.getElementById("portfolioCount");
    function renderPortfolio() {
      var list = DATA.projects.filter(function (p) {
        var okCat = currentFilter === "all" || p.genre === currentFilter;
        var hay = (p.title + " " + p.genreLabel + " " + p.services.join(" ") + " " + p.short).toLowerCase();
        return okCat && hay.indexOf(query) > -1;
      });
      grid.innerHTML = list.map(projectCard).join("");
      if (noResults) noResults.classList.toggle("show", list.length === 0);
      if (countEl) countEl.textContent = list.length + (list.length === 1 ? " project shown" : " projects shown");
    }
    portfolioRender = renderPortfolio;
    document.querySelectorAll(".chip[data-filter]").forEach(function (chip) {
      chip.addEventListener("click", function () {
        document.querySelectorAll(".chip[data-filter]").forEach(function (c) { c.classList.remove("active"); });
        chip.classList.add("active");
        currentFilter = chip.getAttribute("data-filter");
        renderPortfolio();
      });
    });
    var search = document.getElementById("portfolioSearch");
    if (search) search.addEventListener("input", function () { query = search.value.trim().toLowerCase(); renderPortfolio(); });
    renderPortfolio();
  }

  /* ---------- Portfolio project detail ---------- */
  var detail = document.getElementById("projectDetail");
  if (detail) {
    var pathMatch = location.pathname.match(/project-([^/.]+)\.html/);
    var slug = new URLSearchParams(location.search).get("project") || (pathMatch ? pathMatch[1] : "");
    var p = DATA.projects.filter(function (x) { return x.slug === slug; })[0] || DATA.projects[0];
    var renderDetail = function () {
    document.title = p.title + " | Inkforge Studio";
    var inquiryHref = "contact.html?genre=" + encodeURIComponent(p.genreLabel) + "&book=" + encodeURIComponent(p.title);
    var attachHTML = "";
    if (p.attachments && p.attachments.length) {
      var attachItems = p.attachments.map(function (a) {
        var url = a.url || "";
        var isVideo = /\.(mp4|webm|mov)(\?|$)/i.test(url) || String(a.mime || "").indexOf("video") === 0;
        var isImage = /\.(png|jpe?g|webp|gif)(\?|$)/i.test(url) || String(a.mime || "").indexOf("image") === 0;
        var inner = isVideo ? '<video controls src="' + url + '"></video>'
          : isImage ? '<img src="' + url + '" alt="">'
          : '<p><a href="' + url + '" target="_blank" rel="noopener">Open or download file</a></p>';
        return '<div class="attachment-item"><h3>' + (a.name || "Uploaded file") + '</h3>' + inner + '</div>';
      }).join("");
      attachHTML = '<section class="section-tight" style="background:var(--paper);border-top:1px solid var(--line)"><div class="container"><div class="section-head"><div class="eyebrow">Book Files</div><h2 style="margin-top:16px">Sample pages, trailers, and more</h2></div><div class="attachments">' + attachItems + '</div></div></section>';
    }
    detail.innerHTML =
      '<nav class="crumbs container" style="padding-top:44px"><a href="portfolio.html">Portfolio</a><span>/</span>' + p.genreLabel +
      '<div class="project-layout container" style="padding:18px 0 0">' +
      '<div class="project-cover">' + coverHTML(p) +
      '<p class="hint mt" style="text-align:center;max-width:420px;margin-left:auto;margin-right:auto">Cover shown as a studio concept presentation. Client work is shared only with permission.</p></div>' +
      '<div><div class="eyebrow">' + p.genreLabel + '</div><h1 style="margin:16px 0 14px">' + p.title + '</h1>' +
      '<p class="lead">' + p.long + '</p>' +
      '<h3 class="mt" style="margin-top:30px">Services provided</h3><ul class="tick-list">' +
      (p.services || []).map(function (s) { return "<li>" + s + "</li>"; }).join("") + '</ul>' +
      '<h3 style="margin-top:30px">What was delivered</h3><ul class="tick-list">' +
      (p.deliverables || []).map(function (s) { return "<li>" + s + "</li>"; }).join("") + '</ul>' +
      '<span class="concept-tag" style="margin-top:22px">' + p.status + '</span>' +
      '<div style="margin-top:28px;display:flex;gap:14px;flex-wrap:wrap"><a class="btn btn-dark" href="' + inquiryHref + '">Start a Similar Project</a>' +
      '<a class="btn" href="portfolio.html">Back to Portfolio</a></div></div></div>' +
      attachHTML + '<section class="section"><div class="container"><div class="section-head"><div class="eyebrow">Interior Preview</div><h2 style="margin-top:16px">How the pages feel</h2><p class="lead">' + p.interiorNote + '</p></div>' +
      '<div class="interior-preview"><div><h4>Chapter Opening</h4><div class="text-lines"></div></div>' +
      '<div><h4>Body Pages</h4><div class="text-lines"></div></div></div>' +
      '<p class="hint mt">Interior shown as a typographic concept preview.</p></div></section>' +
      '<section style="padding-bottom:100px"><div class="container"><div class="section-head"><div class="eyebrow">Before and After</div><h2 style="margin-top:16px">What changed</h2></div>' +
      '<div class="ba"><div class="ba-box before"><h3>Before</h3><ul>' + (p.before || []).map(function (s) { return "<li>" + s + "</li>"; }).join("") + '</ul></div>' +
      '<div class="ba-box"><h3>After</h3><ul>' + (p.after || []).map(function (s) { return "<li>" + s + "</li>"; }).join("") + '</ul></div></div></div></section>';
    };
    renderDetail();
    fetch("/api/projects", { headers: { "Accept": "application/json" } })
      .then(function (r) { if (!r.ok) throw new Error("no api"); return r.json(); })
      .then(function (projects) {
        var found = null;
        projects.forEach(function (x) { if (x.slug === slug) found = x; });
        if (found) { p = found; renderDetail(); }
      })
      .catch(function () { /* static preview keeps the built-in rendering */ });
  }

  /* ---------- Insights listing ---------- */
  function articleCard(a) {
    return '<article class="article-card"><a class="img-wrap" href="article-' + a.slug + '.html"><img src="' + a.image + '" alt="" loading="lazy"></a>' +
      '<div class="meta cat">' + a.category + '<span class="dot">·</span>' + a.minutes + ' min read</div>' +
      '<h3><a href="article-' + a.slug + '.html">' + a.title + '</a></h3><p>' + a.excerpt + '</p>' +
      '<p class="mt"><a class="link-arrow" href="article-' + a.slug + '.html">Read Article <span aria-hidden="true">→</span></a></p></article>';
  }
  var articlesGrid = document.getElementById("articlesGrid");
  if (articlesGrid) {
    var cat = "all", aq = "";
    var noArt = document.getElementById("noArticles");
    function renderArticles() {
      var list = DATA.articles.filter(function (a) {
        var ok = cat === "all" || a.category === cat;
        var hay = (a.title + " " + a.category + " " + a.excerpt).toLowerCase();
        return ok && hay.indexOf(aq) > -1;
      });
      articlesGrid.innerHTML = list.map(articleCard).join("");
      if (noArt) noArt.classList.toggle("show", list.length === 0);
    }
    document.querySelectorAll(".chip[data-cat]").forEach(function (chip) {
      chip.addEventListener("click", function () {
        document.querySelectorAll(".chip[data-cat]").forEach(function (c) { c.classList.remove("active"); });
        chip.classList.add("active");
        cat = chip.getAttribute("data-cat");
        renderArticles();
      });
    });
    var aSearch = document.getElementById("articleSearch");
    if (aSearch) aSearch.addEventListener("input", function () { aq = aSearch.value.trim().toLowerCase(); renderArticles(); });
    renderArticles();
  }

  /* ---------- Article detail ---------- */
  var articleDetail = document.getElementById("articleDetail");
  if (articleDetail) {
    var articlePathMatch = location.pathname.match(/article-([^/.]+)\.html/);
    var aslug = new URLSearchParams(location.search).get("article") || (articlePathMatch ? articlePathMatch[1] : "");
    var art = DATA.articles.filter(function (x) { return x.slug === aslug; })[0] || DATA.articles[0];
    document.title = art.title + " | Inkforge Studio";
    var body = art.sections.map(function (s) {
      return "<h2>" + s.h + "</h2>" + s.p.map(function (par) { return "<p>" + par + "</p>"; }).join("");
    }).join("");
    var related = DATA.articles.filter(function (x) { return x.slug !== art.slug && x.category === art.category; })
      .concat(DATA.articles.filter(function (x) { return x.slug !== art.slug && x.category !== art.category; })).slice(0, 3);
    articleDetail.innerHTML =
      '<div class="container"><nav class="crumbs" style="padding-top:44px"><a href="insights.html">Insights</a><span>/</span>' + art.category + '</nav>' +
      '<div style="max-width:860px"><div class="eyebrow">' + art.category + '</div>' +
      '<h1 style="margin:18px 0 16px">' + art.title + '</h1>' +
      '<p class="meta">' + art.minutes + ' min read<span class="dot">·</span>Inkforge Studio</p></div>' +
      '<img class="article-hero-img" src="' + art.image + '" alt="">' +
      '<div class="prose">' + body +
      '<div class="note-box" style="margin-top:44px"><strong>Thinking about your own manuscript?</strong><br>Every project begins with a conversation. Tell us where your book stands and what kind of help it needs, and we will reply with honest next steps. <a class="link-arrow mt" href="contact.html">Start Your Project <span aria-hidden="true">→</span></a></div></div>' +
      '<div class="related"><div class="section-head"><div class="eyebrow">Keep Reading</div><h2 style="margin-top:16px">Related Articles</h2></div>' +
      '<div class="article-grid">' + related.map(articleCard).join("") + '</div></div></div>';
  }

  /* ---------- Latest articles on the home page ---------- */
  var latest = document.getElementById("latestArticles");
  if (latest) latest.innerHTML = DATA.articles.slice(0, 3).map(articleCard).join("");

  /* ---------- Related portfolio cards on service pages ---------- */
  function renderRelatedCards() {
    document.querySelectorAll("[data-portfolio-card]").forEach(function (card) {
    var rp = DATA.projects.filter(function (x) { return x.slug === card.getAttribute("data-portfolio-card"); })[0];
    if (rp) card.innerHTML = '<a href="portfolio-project.html?project=' + rp.slug + '" aria-label="View project: ' + rp.title + '">' + coverHTML(rp) + '</a><div class="book-meta"><div class="genre">' + rp.genreLabel + '</div><h3><a href="portfolio-project.html?project=' + rp.slug + '">' + rp.title + '</a></h3><p>' + rp.short + '</p><span class="concept-tag">' + rp.status + '</span></div>';
    });
  }
  renderRelatedCards();

  /* ---------- Shared attachments builder ---------- */
  function attachmentHTML(p) {
    if (!p.attachments || !p.attachments.length) return "";
    var attachItems = p.attachments.map(function (a) {
      var url = a.url || "";
      var isVideo = /\.(mp4|webm|mov)(\?|$)/i.test(url) || String(a.mime || "").indexOf("video") === 0;
      var isImage = /\.(png|jpe?g|webp|gif)(\?|$)/i.test(url) || String(a.mime || "").indexOf("image") === 0;
      var inner = isVideo ? '<video controls src="' + url + '"></video>'
        : isImage ? '<img src="' + url + '" alt="">'
        : '<p><a href="' + url + '" target="_blank" rel="noopener">Open or download file</a></p>';
      return '<div class="attachment-item"><h3>' + (a.name || "Uploaded file") + '</h3>' + inner + '</div>';
    }).join("");
    return '<section class="section-tight" style="background:var(--paper);border-top:1px solid var(--line)"><div class="container"><div class="section-head"><div class="eyebrow">Book Files</div><h2 style="margin-top:16px">Sample pages, trailers, and more</h2></div><div class="attachments">' + attachItems + '</div></div></section>';
  }

  /* ---------- Live data refresh from the server (Neon) ---------- */
  function patchStaticDetail(projects) {
    var coverEl = document.querySelector(".project-cover .book-cover");
    if (!coverEl) return;
    var m = location.pathname.match(/project-([^/.]+)\.html/);
    if (!m) return;
    var found = null;
    projects.forEach(function (x) { if (x.slug === m[1]) found = x; });
    if (!found) return;
    if (found.coverImageUrl) {
      coverEl.classList.add("has-image");
      coverEl.innerHTML = '<img class="cover-img" src="' + found.coverImageUrl + '" alt="">';
    }
    if (found.attachments && found.attachments.length) {
      var holder = document.createElement("div");
      holder.innerHTML = attachmentHTML(found);
      var layout = document.querySelector(".project-layout");
      if (layout && layout.parentNode && holder.firstChild) {
        layout.parentNode.insertBefore(holder.firstChild, layout.nextSibling);
      }
    }
  }
  function refreshProjectsFromApi() {
    fetch("/api/projects", { headers: { "Accept": "application/json" } })
      .then(function (r) { if (!r.ok) throw new Error("no api"); return r.json(); })
      .then(function (projects) {
        if (!Array.isArray(projects) || !projects.length) return;
        DATA.projects = projects;
        renderFeatured();
        if (typeof portfolioRender === "function") portfolioRender();
        renderRelatedCards();
        patchStaticDetail(projects);
      })
      .catch(function () { /* static preview: keep built-in data */ });
  }
  refreshProjectsFromApi();

  /* ---------- Inquiry form ---------- */
  var form = document.getElementById("inquiryForm");
  if (form) {
    var CONTACT = window.INKFORGE_CONTACT_EMAIL || "inkforgestudio07@gmail.com";
    var params = new URLSearchParams(location.search);
    var svcMap = {
      "editorial": "Editorial Services", "design": "Book Design and Illustration",
      "formatting": "Book Formatting", "publishing": "Publishing Support", "writing": "Writing and Content Support"
    };
    var wanted = params.get("service");
    if (wanted) {
      var label = svcMap[wanted] || wanted;
      form.querySelectorAll('input[name="services"]').forEach(function (cb) {
        if (cb.value === label) cb.checked = true;
      });
    }
    var genreParam = params.get("genre");
    if (genreParam) {
      var gsel = document.getElementById("f_genre");
      if (gsel) {
        var gp = genreParam.toLowerCase();
        var aliases = [
          [["children", "picture"], "Children's Picture Book"],
          [["journal", "workbook"], "Journal / Workbook"],
          [["memoir"], "Memoir / Biography"],
          [["fantasy"], "Fantasy / Science Fiction"],
          [["sci-fi"], "Fantasy / Science Fiction"]
        ];
        var target = genreParam;
        aliases.forEach(function (pair) {
          if (pair[0].every(function (w) { return gp.indexOf(w) > -1; })) target = pair[1];
        });
        for (var i = 0; i < gsel.options.length; i++) {
          if (gsel.options[i].text.toLowerCase() === target.toLowerCase()) { gsel.selectedIndex = i; break; }
        }
      }
    }
    var bookParam = params.get("book");
    if (bookParam) { var bt = document.getElementById("f_title"); if (bt) bt.value = bookParam; }

    var status = document.getElementById("formStatus");
    var submitBtn = document.getElementById("submitBtn");

    function setErr(input, msg) {
      var field = input.closest(".field");
      if (!field) return;
      field.classList.toggle("invalid", !!msg);
      var err = field.querySelector(".err");
      if (err && msg) err.textContent = msg;
    }
    function validate() {
      var ok = true;
      function need(id, msg, test) {
        var el = document.getElementById(id);
        var bad = !el.value.trim() || (test && !test(el.value.trim()));
        setErr(el, bad ? msg : "");
        if (bad) ok = false;
        return el;
      }
      need("f_name", "Please tell us your name.");
      need("f_email", "Please enter a valid email address.", function (v) { return /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v); });
      need("f_title", "Please give your book a working title. A placeholder is fine.");
      need("f_genre", "Please choose the closest genre.");
      need("f_status", "Please tell us where the manuscript stands.");
      need("f_platform", "Please choose a preferred publishing platform.");
      need("f_budget", "Please choose an estimated budget range.");
      var wc = document.getElementById("f_wordcount");
      if (wc.value && (isNaN(Number(wc.value)) || Number(wc.value) < 0)) { setErr(wc, "Word count should be a number."); ok = false; } else setErr(wc, "");
      var checked = form.querySelectorAll('input[name="services"]:checked');
      var svcField = document.getElementById("servicesField");
      if (svcField) {
        svcField.classList.toggle("invalid", checked.length === 0);
        var serr = svcField.querySelector(".err");
        if (serr) serr.textContent = checked.length === 0 ? "Please select at least one service." : "";
        if (checked.length === 0) ok = false;
      }
      var desc = document.getElementById("f_desc");
      if (desc.value.trim().length < 20) { setErr(desc, "A sentence or two about the book helps us reply well. Please add at least a short paragraph."); ok = false; } else setErr(desc, "");
      var consent = document.getElementById("f_consent");
      if (!consent.checked) {
        var cwrap = consent.closest(".field") || consent.parentElement;
        if (cwrap) { cwrap.classList.toggle("invalid", true); var cerr = cwrap.querySelector(".err"); if (cerr) cerr.textContent = "Please confirm your consent so we can use these details to reply."; }
        ok = false;
      } else {
        var cw2 = consent.closest(".field") || consent.parentElement;
        if (cw2) cw2.classList.remove("invalid");
      }
      var fileInput = document.getElementById("f_file");
      if (fileInput && fileInput.files.length) {
        var f = fileInput.files[0];
        if (f.size > 10 * 1024 * 1024) { setErr(fileInput, "That file is over 10 MB. Please attach it to your email instead, or send a smaller sample."); ok = false; }
        else setErr(fileInput, "");
      }
      return ok;
    }

    function buildSummary() {
      var val = function (id) { var el = document.getElementById(id); return el ? el.value.trim() : ""; };
      var services = Array.prototype.map.call(form.querySelectorAll('input[name="services"]:checked'), function (cb) { return cb.value; }).join(", ");
      var file = document.getElementById("f_file");
      var fname = file && file.files.length ? file.files[0].name : "None attached yet";
      var lines = [
        "New project inquiry from the Inkforge Studio website", "",
        "Name: " + val("f_name"),
        "Email: " + val("f_email"),
        "Book title: " + val("f_title"),
        "Genre: " + val("f_genre"),
        "Word count: " + (val("f_wordcount") || "Not provided"),
        "Manuscript status: " + val("f_status"),
        "Services requested: " + services,
        "Preferred platform: " + val("f_platform"),
        "Estimated budget: " + val("f_budget"),
        "Desired completion: " + (val("f_date") || "Flexible"),
        "Reference file noted: " + fname, "",
        "About the project:", val("f_desc")
      ];
      return { subject: "Project inquiry: " + val("f_title"), body: lines.join("\n") };
    }

    function saveToInbox() {
      try {
        var val = function (id) { var el = document.getElementById(id); return el ? el.value.trim() : ""; };
        var services = Array.prototype.map.call(form.querySelectorAll('input[name="services"]:checked'), function (cb) { return cb.value; });
        var file = document.getElementById("f_file");
        var msg = {
          id: "msg-" + Date.now(), date: new Date().toISOString(), read: false,
          name: val("f_name"), email: val("f_email"), title: val("f_title"), genre: val("f_genre"),
          wordcount: val("f_wordcount"), status: val("f_status"), services: services,
          platform: val("f_platform"), budget: val("f_budget"), desiredDate: val("f_date"),
          description: val("f_desc"), fileName: file && file.files.length ? file.files[0].name : ""
        };
        var inbox = JSON.parse(localStorage.getItem("inkforge_inbox_v1") || "[]");
        if (!Array.isArray(inbox)) inbox = [];
        inbox.unshift(msg);
        localStorage.setItem("inkforge_inbox_v1", JSON.stringify(inbox.slice(0, 100)));
      } catch (e) {}
    }

    function showStatus(title, html) {
      if (!status) return;
      status.innerHTML = "<h3>" + title + "</h3>" + html;
      status.classList.add("show");
      status.scrollIntoView({ behavior: "smooth", block: "center" });
    }

    form.addEventListener("submit", function (e) {
      e.preventDefault();
      /* Honeypot: silently stop bots without telling them anything useful. */
      var hp = form.querySelector('input[name="company_website"]');
      if (hp && hp.value) return;
      if (!validate()) {
        showStatus("A few details need attention", "<p>Please review the highlighted fields above and try again. Nothing has been sent yet.</p>");
        return;
      }
      submitBtn.classList.add("loading");
      submitBtn.disabled = true;
      var summary = buildSummary();
      saveToInbox();
      var endpoint = window.INKFORGE_FORM_ENDPOINT || "";
      var done = function (delivered) {
        submitBtn.classList.remove("loading");
        submitBtn.disabled = false;
        if (delivered) {
          showStatus("Thank you. Your inquiry has been sent.", "<p>We have received your project details and will reply to the email address you provided. Please keep your manuscript files ready, and we may ask you to share them securely once we have spoken.</p>");
          form.reset();
          return;
        }
        var mailto = "mailto:" + CONTACT + "?subject=" + encodeURIComponent(summary.subject) + "&body=" + encodeURIComponent(summary.body);
        showStatus("Your inquiry is ready to send", "<p>Your details have been checked and prepared. Because this website does not yet have a secure submission server connected, nothing has been sent automatically and we do not want to claim otherwise.</p>" +
          "<p style='margin-top:12px'>Please use the button below to open your email app with your inquiry addressed to <strong>" + CONTACT + "</strong>. If you selected a reference file, attach it to that email before sending. Prefer to write directly? Email us at the same address any time.</p>" +
          "<a class='btn btn-dark' href='" + mailto.replace(/'/g, "%27") + "'>Open Email and Send Inquiry</a> " +
          "<button type='button' class='btn' id='copySummaryBtn'>Copy Inquiry Text</button>" +
          "<p class='hint' style='margin-top:14px'>Your information stays in your own email until you choose to send it.</p>");
        var copyBtn = document.getElementById("copySummaryBtn");
        if (copyBtn) copyBtn.addEventListener("click", function () {
          var text = summary.subject + "\n\n" + summary.body;
          if (navigator.clipboard) navigator.clipboard.writeText(text).then(function () { copyBtn.textContent = "Copied"; });
        });
      };
      if (endpoint) {
        var fv = function (id) { var el = document.getElementById(id); return el ? el.value.trim() : ""; };
        var fileEl = document.getElementById("f_file");
        var payload = {
          full_name: fv("f_name"), email: fv("f_email"), title: fv("f_title"), genre: fv("f_genre"),
          word_count: fv("f_wordcount"), manuscript_status: fv("f_status"),
          services: Array.prototype.map.call(form.querySelectorAll('input[name="services"]:checked'), function (cb) { return cb.value; }),
          platform: fv("f_platform"), budget: fv("f_budget"), desired_date: fv("f_date"),
          project_description: fv("f_desc"),
          file_name: fileEl && fileEl.files.length ? fileEl.files[0].name : "",
          company_website: hp && hp.value ? hp.value : ""
        };
        fetch(endpoint, { method: "POST", headers: { "Content-Type": "application/json", "Accept": "application/json" }, body: JSON.stringify(payload) })
          .then(function (r) { done(r.ok); })
          .catch(function () { done(false); });
      } else {
        setTimeout(function () { done(false); }, 700);
      }
    });

    form.querySelectorAll("input,select,textarea").forEach(function (el) {
      el.addEventListener("input", function () { var f = el.closest(".field"); if (f) f.classList.remove("invalid"); });
      el.addEventListener("change", function () { var f = el.closest(".field"); if (f) f.classList.remove("invalid"); });
    });
  }
})();
