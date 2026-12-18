"""Generate index.html (single-file offline demo) from reel_hooks/data.py.

Run: python3 build_demo.py
The demo page embeds the same templates, works offline, and is
suitable for GitHub Pages (serve index.html from repo root).
"""

import json
import pathlib

from reel_hooks.data import CATEGORIES, DEFAULT_TOPICS

HTML = """<!DOCTYPE html>
<html lang="ml">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Malayalam Reel Hook Generator — Free</title>
<meta name="description" content="Free Malayalam/Manglish Instagram Reel hook, caption, hashtag and pinned-comment generator. No signup.">
<style>
  body{font-family:system-ui,sans-serif;margin:0;background:#0f1220;color:#f2f4ff}
  main{max-width:640px;margin:0 auto;padding:24px 16px 48px}
  h1{font-size:28px;margin:8px 0 4px}
  .sub{color:#aab3d6;margin:0 0 20px}
  label{display:block;margin:14px 0 6px;font-weight:600}
  select,input{width:100%;box-sizing:border-box;padding:12px;border-radius:10px;border:1px solid #333a5e;background:#171b31;color:#f2f4ff;font-size:16px}
  button{cursor:pointer;border:0;border-radius:10px;padding:12px 18px;font-size:16px;font-weight:700}
  #go{width:100%;margin-top:18px;background:#ffcf3f;color:#171200}
  .card{background:#171b31;border:1px solid #2a3054;border-radius:14px;padding:16px;margin-top:16px}
  .card h2{font-size:15px;text-transform:uppercase;letter-spacing:.06em;color:#ffcf3f;margin:0 0 10px}
  .hook{padding:10px 0;border-bottom:1px solid #2a3054}
  .hook:last-child{border-bottom:0}
  .copy{float:right;background:#232947;color:#f2f4ff;padding:6px 12px;font-size:13px}
  footer{color:#7c86b3;font-size:13px;margin-top:28px;text-align:center}
</style>
</head>
<body>
<main>
  <h1>🎬 Malayalam Reel Hook Generator</h1>
  <p class="sub">Free aanu, signup venda. Category select cheyyu, topic type cheyyu, hook + caption + hashtags ready!</p>

  <label for="cat">Category</label>
  <select id="cat"></select>

  <label for="topic">Topic (ningalude vishayam)</label>
  <input id="topic" placeholder="e.g. bus stop-ile aparichithan">

  <button id="go">Hook undakku ✨</button>
  <div id="out"></div>

  <footer>Open source (MIT) · Templates original aanu · Share cheyyu creator friends-inu 🤝</footer>
</main>
<script>
const DATA = __DATA__;
const DEFAULTS = __DEFAULTS__;
const catSel = document.getElementById('cat');
Object.keys(DATA).forEach(k => {
  const o = document.createElement('option');
  o.value = k; o.textContent = DATA[k].label; catSel.appendChild(o);
});
catSel.value = 'story';
function pick(a){ return a[Math.floor(Math.random()*a.length)]; }
function shuffle(a){ a=[...a]; for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]];} return a; }
function fill(t, topic){ return t.split('{topic}').join(topic); }
function esc(s){ const d=document.createElement('div'); d.textContent=s; return d.innerHTML; }
function card(title, bodyHtml, copyText){
  return `<section class="card"><button class="copy" data-copy="${esc(copyText)}">Copy</button><h2>${title}</h2>${bodyHtml}</section>`;
}
function generate(){
  const cat = catSel.value;
  const topic = document.getElementById('topic').value.trim() || DEFAULTS[cat];
  const d = DATA[cat];
  const hooks = shuffle(d.hooks).slice(0,5).map(t=>fill(t,topic));
  const caption = fill(pick(d.captions), topic);
  const tags = shuffle(d.hashtags).join(' ');
  const pinned = pick(d.pinned);
  document.getElementById('out').innerHTML =
    card('Hooks — first 3 seconds', hooks.map(h=>`<div class="hook">${esc(h)}</div>`).join(''), hooks.join('\\n')) +
    card('Caption', `<div>${esc(caption)}</div>`, caption) +
    card('Hashtags', `<div>${esc(tags)}</div>`, tags) +
    card('Pinned comment', `<div>${esc(pinned)}</div>`, pinned);
  document.querySelectorAll('.copy').forEach(b=>{
    b.onclick=()=>{ navigator.clipboard.writeText(b.dataset.copy); b.textContent='Copied ✓'; setTimeout(()=>b.textContent='Copy',1200); };
  });
}
document.getElementById('go').onclick = generate;
generate();
</script>
</body>
</html>
"""


def main():
    html = HTML.replace("__DATA__", json.dumps(CATEGORIES, ensure_ascii=False))
    html = html.replace("__DEFAULTS__", json.dumps(DEFAULT_TOPICS, ensure_ascii=False))
    out = pathlib.Path(__file__).parent / "index.html"
    out.write_text(html, encoding="utf-8")
    print("wrote", out, len(html), "bytes")


if __name__ == "__main__":
    main()
