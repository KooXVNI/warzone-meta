// Verifică dacă a apărut un patch nou de Warzone pe callofduty.com.
// Dacă găsește un link de patch notes Warzone care nu e încă în data/patches.json,
// deschide un issue în repo (o singură dată pentru fiecare link).
// Rulează din GitHub Actions; are nevoie de GITHUB_TOKEN și GITHUB_REPOSITORY.

import { readFile } from "node:fs/promises";

const INDEX = "https://www.callofduty.com/patchnotes";
const repo = process.env.GITHUB_REPOSITORY;
const token = process.env.GITHUB_TOKEN;

const known = JSON.parse(await readFile(new URL("../data/patches.json", import.meta.url), "utf8"))
  .map(p => p.url.replace(/\/$/, ""));

let html;
try {
  const res = await fetch(INDEX, { headers: { "User-Agent": "Mozilla/5.0 (warzone-meta patch checker)" } });
  if (!res.ok) throw new Error(`HTTP ${res.status}`);
  html = await res.text();
} catch (e) {
  console.log(`::warning::Nu am putut citi ${INDEX}: ${e.message}. Încerc din nou la următoarea rulare.`);
  process.exit(0);
}

// linkuri de forma /patchnotes/AAAA/LL/...warzone...
const links = [...new Set(
  [...html.matchAll(/href="((?:https:\/\/www\.callofduty\.com)?\/patchnotes\/\d{4}\/\d{2}\/[^"#?]*warzone[^"#?]*)"/gi)]
    .map(m => (m[1].startsWith("http") ? m[1] : "https://www.callofduty.com" + m[1]).replace(/\/$/, ""))
)];
console.log(`Găsite ${links.length} linkuri Warzone pe pagina de patch notes.`);

// ignorăm patch-urile mai vechi decât cel mai nou patch deja trecut în aplicație
const ym = u => (u.match(/\/patchnotes\/(\d{4})\/(\d{2})\//) || []).slice(1).join("");
const newestKnown = known.map(ym).sort().pop() || "000000";
const fresh = links.filter(l => !known.includes(l) && ym(l) >= newestKnown);
if (!fresh.length) { console.log("Niciun patch nou."); process.exit(0); }

const gh = (path, opts = {}) => fetch(`https://api.github.com/repos/${repo}${path}`, {
  ...opts,
  headers: { Authorization: `Bearer ${token}`, Accept: "application/vnd.github+json", "Content-Type": "application/json" }
}).then(r => r.json());

const existing = await gh(`/issues?state=all&labels=patch-nou&per_page=100`);
const already = new Set((Array.isArray(existing) ? existing : []).map(i => i.body || "").join("\n").match(/https:\/\/www\.callofduty\.com\/patchnotes\/\S+/g) || []);

for (const url of fresh) {
  if (already.has(url)) { console.log(`Issue deja deschis pentru ${url}`); continue; }
  const slug = url.split("/").pop();
  const issue = await gh("/issues", {
    method: "POST",
    body: JSON.stringify({
      title: `Patch nou Warzone: ${slug}`,
      labels: ["patch-nou"],
      body: `A apărut un patch notes nou pe callofduty.com:\n\n${url}\n\nDe făcut:\n- [ ] adaugă buff-urile/nerf-urile în \`data/patches.json\`\n- [ ] verifică dacă s-a schimbat meta în \`data/meta.json\`\n`
    })
  });
  console.log(issue.html_url ? `Issue creat: ${issue.html_url}` : `Eroare la issue: ${JSON.stringify(issue)}`);
}
