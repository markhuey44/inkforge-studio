/* Inkforge Studio configuration.
   The inquiry form posts to the site's own API (/api/inquiries) when the
   Node server (server.js, used on Render) is running. When the site is
   viewed as plain static files without that server, the form gracefully
   falls back to preparing an email draft instead of claiming delivery. */
window.INKFORGE_FORM_ENDPOINT = "/api/inquiries";
window.INKFORGE_CONTACT_EMAIL = "inkforgestudio07@gmail.com";
