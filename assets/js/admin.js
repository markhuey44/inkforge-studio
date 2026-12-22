/* Inkforge Studio Admin
   Two modes:
   - Live mode (Render Node server): signs in via /api/admin/login with the
     ADMIN_PASSWORD environment variable, and portfolio projects + messages
     are stored on the server (persistent disk). This is the production path.
   - Preview mode (static files only, no server): falls back to a demo
     password and browser local storage so the dashboard can be tested.
   The demo password below is NEVER used in production when ADMIN_PASSWORD
   is set on the server. */
(function () {
  "use strict";
  var DEMO_PASSWORD = "inkforge-admin";
  var PROJECTS_KEY = "inkforge_admin_projects_v1";
  var INBOX_KEY = "inkforge_inbox_v1";
  var SESSION_KEY = "inkforge_admin_ok";
  var DATA = window.INKFORGE_DATA || { projects: [] };

  var loginView = document.getElementById("loginView");
  var dashboardView = document.getElementById("dashboardView");
  if (!loginView || !dashboardView) return;

  var mode = "local"; /* "local" | "api" */
  var projectsCache = [];
  var inboxCache = [];

  function esc(s) {
    return String(s == null ? "" : s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
  }
  function loadJSON(key, fallback) {
    try { var v = JSON.parse(localStorage.getItem(key) || "null"); return Array.isArray(v) ? v : fallback; }
    catch (e) { return fallback; }
  }
  function saveJSON(key, value) { try { localStorage.setItem(key, JSON.stringify(value)); } catch (e) {} }
  function slugify(text) {
    return String(text || "project").toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-+|-+$/g, "") || "project";
  }

  function readFileDataUrl(file) {
    return new Promise(function (resolve, reject) {
      var reader = new FileReader();
      reader.onload = function () { resolve(reader.result); };
      reader.onerror = function () { reject(new Error("Could not read " + file.name)); };
      reader.readAsDataURL(file);
    });
  }

  async function uploadOne(file) {
    var dataUrl = await readFileDataUrl(file);
    if (mode === "api") {
      var r = await apiFetch("/api/admin/uploads", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ name: file.name, type: file.type, data: dataUrl })
      });
      var result = await r.json().catch(function () { return {}; });
      if (!r.ok) throw new Error(result.error || ("Upload failed for " + file.name));
      return result;
    }
    if (file.size > 2 * 1024 * 1024) {
      throw new Error("Preview mode can only store files up to 2MB (" + file.name + "). On the live server up to 25MB is allowed.");
    }
    return { url: dataUrl, name: file.name, size: file.size, mime: file.type };
  }

  var coverInputEl = document.getElementById("f_coverfile");
  if (coverInputEl) coverInputEl.addEventListener("change", function () {
    var prev = document.getElementById("coverPreview");
    if (prev && coverInputEl.files && coverInputEl.files.length) {
      prev.src = URL.createObjectURL(coverInputEl.files[0]);
      prev.hidden = false;
    }
  });

  /* ---------- Local (preview) storage ---------- */
  function loadLocalProjects() {
    var saved = localStorage.getItem(PROJECTS_KEY);
    if (saved === null) {
      var initial = JSON.parse(JSON.stringify(DATA.projects || []));
      saveJSON(PROJECTS_KEY, initial);
      return initial;
    }
    return loadJSON(PROJECTS_KEY, []);
  }
  function loadLocalInbox() { return loadJSON(INBOX_KEY, []); }

  /* ---------- API helpers ---------- */
  function apiFetch(pathname, options) {
    var opts = options || {};
    opts.credentials = "same-origin";
    opts.headers = Object.assign({ "Accept": "application/json" }, opts.headers || {});
    return fetch(pathname, opts);
  }
  async function probeApi() {
    try {
      var r = await apiFetch("/api/health");
      if (!r.ok) return false;
      var j = await r.json();
      return !!(j && j.api);
    } catch (e) { return false; }
  }
  async function loadFromApi() {
    var pr = await apiFetch("/api/admin/projects");
    if (pr.ok) projectsCache = await pr.json();
    var mr = await apiFetch("/api/admin/messages");
    if (mr.ok) inboxCache = await mr.json();
    saveJSON(PROJECTS_KEY, projectsCache); /* mirror for public pages in this browser */
  }
  function loadFromLocal() {
    projectsCache = loadLocalProjects();
    inboxCache = loadLocalInbox();
  }
  function getProjects() { return projectsCache; }
  function getInbox() { return inboxCache; }
  function setProjects(list) {
    projectsCache = list;
    saveJSON(PROJECTS_KEY, list);
  }
  function setInbox(list) {
    inboxCache = list;
    if (mode === "local") saveJSON(INBOX_KEY, list);
  }

  /* ---------- Login / logout ---------- */
  function showDashboard() {
    loginView.hidden = true;
    dashboardView.hidden = false;
    if (mode === "api") {
      var resetBtn = document.getElementById("resetProjectsBtn");
      if (resetBtn) resetBtn.hidden = true;
    }
    renderAll();
  }
  function showLogin() {
    dashboardView.hidden = true;
    loginView.hidden = false;
  }
  var passwordInput = document.getElementById("adminPassword");
  var loginForm = document.getElementById("loginForm");
  if (loginForm) loginForm.addEventListener("submit", async function (e) {
    e.preventDefault();
    var err = document.getElementById("loginError");
    var pw = passwordInput.value;
    if (mode === "api") {
      try {
        var r = await apiFetch("/api/admin/login", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ password: pw })
        });
        if (r.ok) {
          if (err) err.textContent = "";
          passwordInput.value = "";
          await loadFromApi();
          showDashboard();
          return;
        }
        if (err) err.textContent = "That password does not match. Please try again.";
        return;
      } catch (e2) { /* fall through to demo check below */ }
    }
    if (pw === DEMO_PASSWORD) {
      mode = "local";
      try { sessionStorage.setItem(SESSION_KEY, "1"); } catch (err2) {}
      if (err) err.textContent = "";
      passwordInput.value = "";
      loadFromLocal();
      showDashboard();
    } else if (err) {
      err.textContent = "That password does not match. Please try again.";
    }
  });
  var logoutBtn = document.getElementById("logoutBtn");
  if (logoutBtn) logoutBtn.addEventListener("click", async function () {
    if (mode === "api") {
      try { await apiFetch("/api/admin/logout", { method: "POST" }); } catch (e) {}
    }
    try { sessionStorage.removeItem(SESSION_KEY); } catch (e) {}
    showLogin();
  });

  /* ---------- Rendering ---------- */
  var editingSlug = "";
  var selectedMsgId = "";

  function renderStats() {
    var projects = getProjects();
    var inbox = getInbox();
    var unread = inbox.filter(function (m) { return !m.read; }).length;
    var set = function (id, v) { var el = document.getElementById(id); if (el) el.textContent = v; };
    set("statProjects", projects.length);
    set("statMessages", inbox.length);
    set("statUnread", unread);
  }

  function renderProjects() {
    var list = document.getElementById("projectList");
    if (!list) return;
    var projects = getProjects();
    if (!projects.length) {
      list.innerHTML = '<div class="note-box">No portfolio projects yet. Use the form above to add your first project.</div>';
      return;
    }
    list.innerHTML = projects.map(function (p) {
      var thumb = p.coverImageUrl ? '<img class="admin-thumb" src="' + esc(p.coverImageUrl) + '" alt="">' : '';
      return '<div class="admin-row">' + thumb + '<div><strong>' + esc(p.title) + '</strong>' +
        '<span class="admin-row-meta">' + esc(p.genreLabel || p.genre || "") + ' · ' + esc(p.status || "") + '</span></div>' +
        '<div class="admin-row-actions">' +
        '<button type="button" class="btn btn-small" data-edit="' + esc(p.slug) + '">Edit</button> ' +
        '<button type="button" class="btn btn-small btn-danger" data-del="' + esc(p.slug) + '">Delete</button>' +
        '</div></div>';
    }).join("");

    list.querySelectorAll("[data-edit]").forEach(function (btn) {
      btn.addEventListener("click", function () { startEdit(btn.getAttribute("data-edit")); });
    });
    list.querySelectorAll("[data-del]").forEach(function (btn) {
      btn.addEventListener("click", function () { deleteProject(btn.getAttribute("data-del")); });
    });
  }

  function renderMessages() {
    var list = document.getElementById("messageList");
    if (!list) return;
    var inbox = getInbox();
    if (!inbox.length) {
      list.innerHTML = '<div class="note-box"><strong>No messages yet.</strong><br>Inquiries submitted through the contact form will appear here. On the live server they are saved instantly; in static preview mode, submissions made on this device appear here too.</div>';
      return;
    }
    list.innerHTML = inbox.map(function (m) {
      var date = "";
      try { date = new Date(m.date).toLocaleString(); } catch (e) {}
      return '<div class="admin-row' + (m.read ? "" : " unread") + '"><div><strong>' + esc(m.title || "(No title)") + '</strong>' +
        '<span class="admin-row-meta">' + esc(m.name || "") + ' · ' + esc(m.email || "") + ' · ' + esc(date) + (m.read ? "" : ' · <b>Unread</b>') + '</span></div>' +
        '<div class="admin-row-actions"><button type="button" class="btn btn-small" data-view-msg="' + esc(m.id) + '">View</button></div></div>';
    }).join("");
    list.querySelectorAll("[data-view-msg]").forEach(function (btn) {
      btn.addEventListener("click", function () { viewMessage(btn.getAttribute("data-view-msg")); });
    });
  }

  function renderAll() { renderStats(); renderProjects(); renderMessages(); }

  /* ---------- Project form ---------- */
  function field(id) { var el = document.getElementById(id); return el ? el.value : ""; }
  function setField(id, v) { var el = document.getElementById(id); if (el) el.value = v == null ? "" : v; }

  function startEdit(slug) {
    var p = getProjects().filter(function (x) { return x.slug === slug; })[0];
    if (!p) return;
    editingSlug = slug;
    setField("f_title", p.title);
    setField("f_genre", (p.genre || "") + "|" + (p.genreLabel || ""));
    setField("f_services", (p.services || []).join(", "));
    setField("f_status", p.status || "Concept project");
    setField("f_coverclass", p.coverClass || "cover-1");
    setField("f_covertop", p.coverTop || "");
    setField("f_covertitle", p.coverTitle || p.title);
    setField("f_short", p.short || "");
    setField("f_long", p.long || "");
    setField("f_interior", p.interiorNote || "");
    setField("f_deliverables", (p.deliverables || []).join("\n"));
    setField("f_before", (p.before || []).join("\n"));
    setField("f_after", (p.after || []).join("\n"));
    var note = document.getElementById("existingFilesNote");
    if (note) {
      var parts = [];
      parts.push(p.coverImageUrl ? "Cover image: uploaded file is set. Choosing a new cover file above will replace it." : "Cover image: none uploaded yet (color cover is used).");
      parts.push(p.attachments && p.attachments.length ? "Book files already attached: " + p.attachments.map(function (a) { return a.name; }).join(", ") + ". New files chosen below will be added to these." : "Book files: none attached yet.");
      note.textContent = parts.join(" ");
    }
    var heading = document.getElementById("projectFormHeading");
    var prevEdit = document.getElementById("coverPreview");
    if (prevEdit) {
      if (p.coverImageUrl) { prevEdit.src = p.coverImageUrl; prevEdit.hidden = false; }
      else { prevEdit.hidden = true; prevEdit.removeAttribute("src"); }
    }
    if (heading) heading.textContent = "Edit Project";
    var cancel = document.getElementById("cancelEditBtn");
    if (cancel) cancel.hidden = false;
    var form = document.getElementById("projectForm");
    if (form) form.scrollIntoView({ behavior: "smooth" });
  }

  function resetForm() {
    editingSlug = "";
    var noteEl = document.getElementById("existingFilesNote");
    if (noteEl) noteEl.textContent = "";
    var prevReset = document.getElementById("coverPreview");
    if (prevReset) { prevReset.hidden = true; prevReset.removeAttribute("src"); }
    var form = document.getElementById("projectForm");
    if (form) form.reset();
    var heading = document.getElementById("projectFormHeading");
    if (heading) heading.textContent = "Add a Portfolio Project";
    var cancel = document.getElementById("cancelEditBtn");
    if (cancel) cancel.hidden = true;
  }

  function lines(text) {
    return String(text || "").split("\n").map(function (s) { return s.trim(); }).filter(Boolean);
  }

  async function deleteProject(slug) {
    var projects = getProjects();
    var p = projects.filter(function (x) { return x.slug === slug; })[0];
    if (!p) return;
    if (!window.confirm('Delete "' + p.title + '" from the portfolio? This cannot be undone here.')) return;
    if (mode === "api") {
      var r = await apiFetch("/api/admin/projects/" + encodeURIComponent(slug), { method: "DELETE" });
      if (!r.ok) { window.alert("Delete failed. Please sign in again and retry."); return; }
      await loadFromApi();
    } else {
      setProjects(projects.filter(function (x) { return x.slug !== slug; }));
    }
    if (editingSlug === slug) resetForm();
    renderAll();
  }

  var projectForm = document.getElementById("projectForm");
  if (projectForm) projectForm.addEventListener("submit", async function (e) {
    e.preventDefault();
    var title = field("f_title").trim();
    var msg = document.getElementById("projectFormMsg");
    if (!title) { if (msg) msg.textContent = "Please give the project a title."; return; }
    var genreParts = field("f_genre").split("|");
    var existingProject = editingSlug ? getProjects().filter(function (x) { return x.slug === editingSlug; })[0] : null;
    var coverImageUrl = existingProject && existingProject.coverImageUrl ? existingProject.coverImageUrl : "";
    var attachments = existingProject && existingProject.attachments ? existingProject.attachments.slice() : [];
    try {
      var coverInput = document.getElementById("f_coverfile");
      if (coverInput && coverInput.files && coverInput.files.length) {
        var coverUp = await uploadOne(coverInput.files[0]);
        coverImageUrl = coverUp.url;
      }
      var filesInput = document.getElementById("f_files");
      if (filesInput && filesInput.files && filesInput.files.length) {
        for (var fi = 0; fi < filesInput.files.length; fi++) {
          attachments.push(await uploadOne(filesInput.files[fi]));
        }
      }
    } catch (uploadErr) {
      if (msg) msg.textContent = uploadErr.message || "Upload failed. Please try again.";
      return;
    }
    var record = {
      title: title,
      genre: genreParts[0] || "nonfiction",
      genreLabel: genreParts.slice(1).join("|") || genreParts[0] || "Nonfiction",
      services: field("f_services").split(",").map(function (s) { return s.trim(); }).filter(Boolean),
      status: field("f_status"),
      coverClass: field("f_coverclass"),
      coverTop: field("f_covertop").trim(),
      coverTitle: field("f_covertitle").trim() || title,
      short: field("f_short").trim(),
      long: field("f_long").trim(),
      deliverables: lines(field("f_deliverables")),
      interiorNote: field("f_interior").trim(),
      before: lines(field("f_before")),
      after: lines(field("f_after")),
      coverImageUrl: coverImageUrl,
      attachments: attachments
    };
    if (mode === "api") {
      var url = editingSlug ? "/api/admin/projects/" + encodeURIComponent(editingSlug) : "/api/admin/projects";
      var r = await apiFetch(url, {
        method: editingSlug ? "PUT" : "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(record)
      });
      if (!r.ok) { if (msg) msg.textContent = "Save failed. Please sign in again and retry."; return; }
      if (msg) msg.textContent = editingSlug ? "Project updated on the server." : "Project added on the server.";
      resetForm();
      await loadFromApi();
      renderAll();
      return;
    }
    var projects = getProjects().slice();
    var slug = editingSlug || slugify(title);
    if (!editingSlug) {
      var base = slug, n = 2;
      while (projects.some(function (x) { return x.slug === slug; })) { slug = base + "-" + n; n++; }
    }
    record.slug = slug;
    if (editingSlug) {
      projects = projects.map(function (x) { return x.slug === editingSlug ? record : x; });
    } else {
      projects.unshift(record);
    }
    setProjects(projects);
    if (msg) msg.textContent = editingSlug ? "Project updated. It now appears that way on the portfolio page in this browser." : "Project added. It now appears on the portfolio page in this browser.";
    resetForm();
    renderAll();
  });

  var cancelBtn = document.getElementById("cancelEditBtn");
  if (cancelBtn) cancelBtn.addEventListener("click", resetForm);

  var resetBtn = document.getElementById("resetProjectsBtn");
  if (resetBtn) resetBtn.addEventListener("click", function () {
    if (mode === "api") {
      var msg = document.getElementById("projectFormMsg");
      if (msg) msg.textContent = "Reset is only available in preview mode. On the live server, edit or delete projects individually.";
      return;
    }
    if (!window.confirm("Reset all portfolios back to the website defaults? Your admin edits in this browser will be cleared.")) return;
    try { localStorage.removeItem(PROJECTS_KEY); } catch (e) {}
    resetForm();
    loadFromLocal();
    renderAll();
  });

  var exportBtn = document.getElementById("exportBtn");
  if (exportBtn) exportBtn.addEventListener("click", function () {
    var blob = new Blob([JSON.stringify(getProjects(), null, 2)], { type: "application/json" });
    var url = URL.createObjectURL(blob);
    var a = document.createElement("a");
    a.href = url;
    a.download = "inkforge-portfolios.json";
    document.body.appendChild(a);
    a.click();
    a.remove();
    setTimeout(function () { URL.revokeObjectURL(url); }, 500);
  });

  /* ---------- Messages ---------- */
  function viewMessage(id) {
    var inbox = getInbox();
    var m = inbox.filter(function (x) { return x.id === id; })[0];
    if (!m) return;
    selectedMsgId = id;
    var detail = document.getElementById("messageDetail");
    var text = document.getElementById("messageDetailText");
    if (!detail || !text) return;
    var linesArr = [
      "From: " + (m.name || "") + " <" + (m.email || "") + ">",
      "Book: " + (m.title || ""),
      "Genre: " + (m.genre || ""),
      "Word count: " + (m.wordcount || "Not provided"),
      "Status: " + (m.status || ""),
      "Services: " + ((m.services || []).join(", ") || "Not specified"),
      "Platform: " + (m.platform || ""),
      "Budget: " + (m.budget || ""),
      "Desired date: " + (m.desiredDate || "Flexible"),
      "File noted: " + (m.fileName || "None"),
      "",
      "Project description:",
      m.description || ""
    ];
    text.textContent = linesArr.join("\n");
    var reply = document.getElementById("replyMailBtn");
    if (reply) reply.href = "mailto:" + (m.email || "") + "?subject=" + encodeURIComponent("Re: " + (m.title || "Your Inkforge Studio inquiry"));
    detail.hidden = false;
    detail.scrollIntoView({ behavior: "smooth" });
  }

  var markBtn = document.getElementById("markReadBtn");
  if (markBtn) markBtn.addEventListener("click", async function () {
    if (!selectedMsgId) return;
    var current = getInbox().filter(function (m) { return m.id === selectedMsgId; })[0];
    if (!current) return;
    if (mode === "api") {
      var r = await apiFetch("/api/admin/messages/" + encodeURIComponent(selectedMsgId), {
        method: "PATCH",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ read: !current.read })
      });
      if (!r.ok) return;
      await loadFromApi();
    } else {
      setInbox(getInbox().map(function (m) {
        if (m.id === selectedMsgId) m.read = !m.read;
        return m;
      }));
    }
    renderAll();
    viewMessage(selectedMsgId);
  });

  var delMsgBtn = document.getElementById("deleteMsgBtn");
  if (delMsgBtn) delMsgBtn.addEventListener("click", async function () {
    if (!selectedMsgId) return;
    if (!window.confirm("Delete this message from the inbox?")) return;
    if (mode === "api") {
      var r = await apiFetch("/api/admin/messages/" + encodeURIComponent(selectedMsgId), { method: "DELETE" });
      if (!r.ok) return;
      await loadFromApi();
    } else {
      setInbox(getInbox().filter(function (m) { return m.id !== selectedMsgId; }));
    }
    selectedMsgId = "";
    var detail = document.getElementById("messageDetail");
    if (detail) detail.hidden = true;
    renderAll();
  });

  /* ---------- Start: prefer live API, fall back to preview mode ---------- */
  (async function init() {
    var apiAvailable = await probeApi();
    if (apiAvailable) {
      mode = "api";
      try {
        var me = await apiFetch("/api/admin/me");
        if (me.ok) {
          await loadFromApi();
          showDashboard();
          return;
        }
      } catch (e) {}
      showLogin();
      return;
    }
    mode = "local";
    loadFromLocal();
    var authed = false;
    try { authed = sessionStorage.getItem(SESSION_KEY) === "1"; } catch (e) {}
    if (authed) showDashboard(); else showLogin();
  })();
})();
