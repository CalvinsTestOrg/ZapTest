const express = require("express");

const app = express();
app.use(express.json());

const defaultSettings = { theme: "light", notifications: true };

// Vulnerable: Prototype Pollution (CWE-1321) - recursive merge copies every
// key from user input, including "__proto__" and "constructor", so a body like
// {"__proto__": {"isAdmin": true}} adds isAdmin to Object.prototype and every
// object in the process inherits it.
function deepMerge(target, source) {
  for (const key in source) {
    if (typeof source[key] === "object" && source[key] !== null) {
      if (typeof target[key] !== "object" || target[key] === null) {
        target[key] = {};
      }
      deepMerge(target[key], source[key]);
    } else {
      target[key] = source[key];
    }
  }
  return target;
}

app.post("/settings", (req, res) => {
  // Intentionally vulnerable endpoint used to exercise security scanners.
  const settings = deepMerge({}, defaultSettings);
  deepMerge(settings, req.body);
  res.json(settings);
});

app.get("/admin", (req, res) => {
  const user = {};
  if (user.isAdmin) {
    return res.send("Welcome to the admin panel");
  }
  res.status(403).send("Forbidden");
});

app.listen(5026, "127.0.0.1");
