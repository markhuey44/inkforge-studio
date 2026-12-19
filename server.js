/* Inkforge Studio server (Render-ready)
   Serves the static website and provides the API used by the contact form
   and the studio admin: project storage, message inbox, and admin login.
   Uses only Node built-ins, plus optional nodemailer for email alerts
   when SMTP environment variables are configured. */
const http = require("http");
const fs = require("fs");
const path = require("path");
const crypto = require("crypto");
const vm = require("vm");

const PORT = process.env.PORT || 3000;
const ROOT = __dirname;

/* ---------- Data store (JSON file, persistent disk on Render) ---------- */
function resolveDataDir() {
  const preferred = process.env.DATA_DIR
    ? path.resolve(process.env.DATA_DIR)
    : path.join(ROOT, "data");
  try {
    fs.mkdirSync(preferred, { recursive: true });
    fs.accessSync(preferred, fs.constants.W_OK);
    return preferred;
  } catch (e) {
    const fallback = path.join(ROOT, "data");
    fs.mkdirSync(fallback, { recursive: true });
    return fallback;
  }
}
const DATA_DIR = resolveDataDir();
const STORE_FILE = path.join(DATA_DIR, "store.json");

function seedProjects() {
  try {
    const code = fs.readFileSync(path.join(ROOT, "assets", "js", "data.js"), "utf8");
    const ctx = { window: {} };
    vm.createContext(ctx);
    vm.runInContext(code, ctx);
    return (ctx.window.INKFORGE_DATA && ctx.window.INKFORGE_DATA.projects) || [];
  } catch (e) {
    console.error("Could not seed projects from data.js:", e.message);
    return [];
  }
}

let store;
function loadStore() {
  try {
    const raw = fs.readFileSync(STORE_FILE, "utf8");
    const parsed = JSON.parse(raw);
    if (Array.isArray(parsed.projects) && Array.isArray(parsed.messages)) return parsed;
  } catch (e) { /* first run */ }
  return { projects: seedProjects(), messages: [] };
}
function saveStore() {
  try {
    fs.mkdirSync(DATA_DIR, { recursive: true });
    fs.writeFileSync(STORE_FILE, JSON.stringify(store, null, 2), "utf8");
  } catch (e) {
    console.error("Could not save store:", e.message);
  }
}
store = loadStore();
saveStore();

/* ---------- Helpers ---------- */
function sendJSON(res, status, obj) {
  const body = JSON.stringify(obj);
  res.writeHead(status, { "Content-Type": "application/json; charset=utf-8", "Cache-Control": "no-store" });
  res.end(body);
}
function readJSONBody(req) {
  return new Promise((resolve, reject) => {
    let size = 0;
    const chunks = [];
    req.on("data", (chunk) => {
      size += chunk.length;
      if (size > 1024 * 1024) { reject(new Error("Payload too large")); req.destroy(); return; }
      chunks.push(chunk);
    });
    req.on("end", () => {
      if (!chunks.length) return resolve({});
      try { resolve(JSON.parse(Buffer.concat(chunks).toString("utf8"))); }
      catch (e) { reject(e); }
    });
    req.on("error", reject);
  });
}
function slugify(text) {
  return String(text || "project").toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-+|-+$/g, "") || "project";
}
function uniqueSlug(base, list, exceptSlug) {
  let slug = base;
  let n = 2;
  while (list.some((p) => p.slug === slug && p.slug !== exceptSlug)) {
    slug = base + "-" + n;
    n++;
  }
  return slug;
}
function isValidEmail(v) { return /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(String(v || "")); }
function linesFrom(v) {
  if (Array.isArray(v)) return v.map((s) => String(s).trim()).filter(Boolean);
  return String(v || "").split("\n").map((s) => s.trim()).filter(Boolean);
}
function servicesFrom(v) {
  if (Array.isArray(v)) return v.map((s) => String(s).trim()).filter(Boolean);
  return String(v || "").split(",").map((s) => String(s).trim()).filter(Boolean);
}

/* ---------- Admin sessions ---------- */
const sessions = new Map();
function passwordOK(candidate) {
  const expected = process.env.ADMIN_PASSWORD || "";
  const given = String(candidate || "");
  if (!expected) {
    /* Local development fallback only. Set ADMIN_PASSWORD on Render. */
    return process.env.NODE_ENV !== "production" && given === "inkforge-admin";
  }
  const a = Buffer.from(given);
  const b = Buffer.from(expected);
  if (a.length !== b.length) return false;
  return crypto.timingSafeEqual(a, b);
}
function sessionToken(req) {
  const header = req.headers.cookie || "";
  const parts = header.split(";").map((s) => s.trim());
  for (const part of parts) {
    if (part.startsWith("inkforge_admin=")) return part.slice("inkforge_admin=".length);
  }
  return "";
}
function isAuthed(req) {
  const token = sessionToken(req);
  if (!token) return false;
  const s = sessions.get(token);
  if (!s || s.expires < Date.now()) { sessions.delete(token); return false; }
  return true;
}
function requireAuth(req, res) {
  if (isAuthed(req)) return true;
  sendJSON(res, 401, { ok: false, error: "Please sign in to the admin first." });
  return false;
}
function isSecureRequest(req) {
  return req.headers["x-forwarded-proto"] === "https" || process.env.NODE_ENV === "production";
}

/* ---------- Optional email notification ---------- */
async function notifyByEmail(msg) {
  const to = process.env.EMAIL_TO;
  if (!to || !process.env.SMTP_HOST) return;
  try {
    const nodemailer = require("nodemailer");
    const transport = nodemailer.createTransport({
      host: process.env.SMTP_HOST,
      port: Number(process.env.SMTP_PORT || 587),
      secure: String(process.env.SMTP_SECURE || "").toLowerCase() === "true",
      auth: process.env.SMTP_USER ? { user: process.env.SMTP_USER, pass: process.env.SMTP_PASS || "" } : undefined,
    });
    await transport.sendMail({
      from: process.env.EMAIL_FROM || "Inkforge Studio Website <no-reply@inkforgestudio.com>",
      to,
      replyTo: msg.email || undefined,
      subject: "New project inquiry: " + (msg.title || "Inkforge Studio website"),
      text: [
        "A new project inquiry was submitted through the Inkforge Studio website.",
        "",
        "Name: " + msg.name,
        "Email: " + msg.email,
        "Book: " + msg.title,
        "Genre: " + msg.genre,
        "Services: " + (msg.services || []).join(", "),
        "Platform: " + msg.platform,
        "Budget: " + msg.budget,
        "",
        "Project description:",
        msg.description || "",
        "",
        "This message is also saved in the studio admin inbox.",
      ].join("\n"),
    });
  } catch (e) {
    console.error("Email notification skipped/failed:", e.message);
  }
}

/* ---------- API ---------- */
async function handleAPI(req, res, pathname) {
  const method = req.method || "GET";

  if (pathname === "/api/health" && method === "GET") {
    return sendJSON(res, 200, { ok: true, api: true, service: "inkforge-studio", time: new Date().toISOString() });
  }
  if (pathname === "/api/projects" && method === "GET") {
    return sendJSON(res, 200, store.projects);
  }

  if (pathname === "/api/inquiries" && method === "POST") {
    let body;
    try { body = await readJSONBody(req); } catch (e) { return sendJSON(res, 400, { ok: false, error: "Invalid request body." }); }
    if (body.company_website) return sendJSON(res, 200, { ok: true }); /* honeypot: silently drop bots */
    const msg = {
      id: "msg-" + Date.now(),
      date: new Date().toISOString(),
      read: false,
      name: String(body.full_name || body.name || "").trim(),
      email: String(body.email || "").trim(),
      title: String(body.title || body.book_title || "").trim(),
      genre: String(body.genre || "").trim(),
      wordcount: String(body.word_count || body.wordcount || "").trim(),
      status: String(body.manuscript_status || body.status || "").trim(),
      services: servicesFrom(body.services),
      platform: String(body.platform || "").trim(),
      budget: String(body.budget || "").trim(),
      desiredDate: String(body.desired_date || body.desiredDate || "").trim(),
      description: String(body.project_description || body.description || "").trim(),
      fileName: String(body.file_name || body.fileName || "").trim(),
    };
    if (!msg.name || !isValidEmail(msg.email) || !msg.title || !msg.services.length || msg.description.length < 10) {
      return sendJSON(res, 400, { ok: false, error: "Please complete the required inquiry fields." });
    }
    store.messages.unshift(msg);
    store.messages = store.messages.slice(0, 500);
    saveStore();
    notifyByEmail(msg).catch(() => {});
    return sendJSON(res, 201, { ok: true, id: msg.id });
  }

  if (pathname === "/api/admin/login" && method === "POST") {
    let body;
    try { body = await readJSONBody(req); } catch (e) { return sendJSON(res, 400, { ok: false, error: "Invalid request body." }); }
    if (!passwordOK(body.password)) return sendJSON(res, 401, { ok: false, error: "Incorrect password." });
    const token = crypto.randomBytes(32).toString("hex");
    sessions.set(token, { expires: Date.now() + 8 * 60 * 60 * 1000 });
    const secure = isSecureRequest(req) ? "; Secure" : "";
    res.setHeader("Set-Cookie", "inkforge_admin=" + token + "; HttpOnly; Path=/; SameSite=Lax; Max-Age=28800" + secure);
    return sendJSON(res, 200, { ok: true });
  }
  if (pathname === "/api/admin/logout" && method === "POST") {
    sessions.delete(sessionToken(req));
    res.setHeader("Set-Cookie", "inkforge_admin=; HttpOnly; Path=/; SameSite=Lax; Max-Age=0");
    return sendJSON(res, 200, { ok: true });
  }
  if (pathname === "/api/admin/me" && method === "GET") {
    if (!isAuthed(req)) return sendJSON(res, 401, { ok: false });
    return sendJSON(res, 200, { ok: true, authenticated: true });
  }

  const projectMatch = pathname.match(/^\/api\/admin\/projects(?:\/(.+))?$/);
  if (projectMatch) {
    if (!requireAuth(req, res)) return;
    const slug = projectMatch[1] ? decodeURIComponent(projectMatch[1]) : "";
    if (method === "GET" && !slug) return sendJSON(res, 200, store.projects);
    if (method === "POST" && !slug) {
      let body;
      try { body = await readJSONBody(req); } catch (e) { return sendJSON(res, 400, { ok: false, error: "Invalid request body." }); }
      if (!String(body.title || "").trim()) return sendJSON(res, 400, { ok: false, error: "A project title is required." });
      const record = normalizeProject(body, uniqueSlug(slugify(body.title), store.projects, ""));
      store.projects.unshift(record);
      saveStore();
      return sendJSON(res, 201, record);
    }
    const existing = store.projects.filter((p) => p.slug === slug)[0];
    if (!existing) return sendJSON(res, 404, { ok: false, error: "Project not found." });
    if (method === "PUT") {
      let body;
      try { body = await readJSONBody(req); } catch (e) { return sendJSON(res, 400, { ok: false, error: "Invalid request body." }); }
      if (!String(body.title || "").trim()) return sendJSON(res, 400, { ok: false, error: "A project title is required." });
      const record = normalizeProject(body, slug);
      store.projects = store.projects.map((p) => (p.slug === slug ? record : p));
      saveStore();
      return sendJSON(res, 200, record);
    }
    if (method === "DELETE") {
      store.projects = store.projects.filter((p) => p.slug !== slug);
      saveStore();
      return sendJSON(res, 200, { ok: true });
    }
    return sendJSON(res, 405, { ok: false, error: "Method not allowed." });
  }

  const messageMatch = pathname.match(/^\/api\/admin\/messages(?:\/(.+))?$/);
  if (messageMatch) {
    if (!requireAuth(req, res)) return;
    const id = messageMatch[1] ? decodeURIComponent(messageMatch[1]) : "";
    if (method === "GET" && !id) return sendJSON(res, 200, store.messages);
    const existing = store.messages.filter((m) => m.id === id)[0];
    if (!existing) return sendJSON(res, 404, { ok: false, error: "Message not found." });
    if (method === "PATCH") {
      let body = {};
      try { body = await readJSONBody(req); } catch (e) { body = {}; }
      existing.read = typeof body.read === "boolean" ? body.read : !existing.read;
      saveStore();
      return sendJSON(res, 200, existing);
    }
    if (method === "DELETE") {
      store.messages = store.messages.filter((m) => m.id !== id);
      saveStore();
      return sendJSON(res, 200, { ok: true });
    }
    return sendJSON(res, 405, { ok: false, error: "Method not allowed." });
  }

  return sendJSON(res, 404, { ok: false, error: "API route not found." });
}

function normalizeProject(body, slug) {
  return {
    slug,
    title: String(body.title || "").trim(),
    genre: String(body.genre || "nonfiction").trim(),
    genreLabel: String(body.genreLabel || body.genre || "Nonfiction").trim(),
    services: servicesFrom(body.services),
    status: String(body.status || "Concept project").trim(),
    coverClass: String(body.coverClass || "cover-1").trim(),
    coverTop: String(body.coverTop || "").trim(),
    coverTitle: String(body.coverTitle || body.title || "").trim(),
    short: String(body.short || "").trim(),
    long: String(body.long || "").trim(),
    deliverables: linesFrom(body.deliverables),
    interiorNote: String(body.interiorNote || "").trim(),
    before: linesFrom(body.before),
    after: linesFrom(body.after),
  };
}

/* ---------- Static files ---------- */
const MIME = {
  ".html": "text/html; charset=utf-8",
  ".css": "text/css; charset=utf-8",
  ".js": "text/javascript; charset=utf-8",
  ".json": "application/json; charset=utf-8",
  ".png": "image/png",
  ".jpg": "image/jpeg",
  ".jpeg": "image/jpeg",
  ".svg": "image/svg+xml",
  ".xml": "application/xml; charset=utf-8",
  ".txt": "text/plain; charset=utf-8",
  ".ico": "image/x-icon",
};

function serveStatic(req, res, pathname) {
  let urlPath = decodeURIComponent(pathname);
  if (urlPath === "/admin" || urlPath === "/admin/") urlPath = "/admin.html";
  if (urlPath.endsWith("/")) urlPath += "index.html";
  const filePath = path.join(ROOT, urlPath);
  const rel = path.relative(ROOT, filePath);
  if (rel.startsWith("..") || path.isAbsolute(rel)) {
    res.writeHead(403, { "Content-Type": "text/plain" });
    return res.end("Forbidden");
  }
  if (rel.startsWith("data" + path.sep) || rel === "data" || rel.includes("store.json")) {
    res.writeHead(404, { "Content-Type": "text/plain" });
    return res.end("Not found");
  }
  fs.stat(filePath, (err, stats) => {
    if (err || !stats.isFile()) {
      const notFound = path.join(ROOT, "404.html");
      res.writeHead(404, { "Content-Type": "text/html; charset=utf-8" });
      return fs.createReadStream(notFound).pipe(res);
    }
    const ext = path.extname(filePath).toLowerCase();
    const cache = ext === ".html" ? "no-cache" : "public, max-age=3600";
    res.writeHead(200, { "Content-Type": MIME[ext] || "application/octet-stream", "Cache-Control": cache });
    fs.createReadStream(filePath).pipe(res);
  });
}

const server = http.createServer(async (req, res) => {
  try {
    const parsed = new URL(req.url, "http://localhost");
    const pathname = parsed.pathname;
    if (pathname.startsWith("/api/")) {
      await handleAPI(req, res, pathname);
    } else if (req.method === "GET" || req.method === "HEAD") {
      serveStatic(req, res, pathname);
    } else {
      res.writeHead(405, { "Content-Type": "text/plain" });
      res.end("Method not allowed");
    }
  } catch (e) {
    console.error("Server error:", e);
    if (!res.headersSent) sendJSON(res, 500, { ok: false, error: "Server error." });
  }
});

server.listen(PORT, "0.0.0.0", () => {
  console.log("Inkforge Studio listening on port " + PORT);
  console.log("Data directory: " + DATA_DIR);
  if (!process.env.ADMIN_PASSWORD) {
    console.log("ADMIN_PASSWORD is not set. Local demo password is enabled only outside production.");
  }
});
