"""Generate a self-contained GitHub Pages demo; never copies local credentials."""
import json, shutil
from pathlib import Path
from engine import CONTEXT, classify
ROOT=Path(__file__).resolve().parent
out=ROOT/'docs'
assets=out/'demo'
assets.mkdir(parents=True,exist_ok=True)
read=lambda p:json.loads((ROOT/p).read_text())
baseline=[{**classify(r['reflection_text'],r['objective_selected'],r['week']),'id':r['record_id'],'synthetic':True} for r in read('data/reflections.json')]
evidence=read('evidence/evaluation.json');evidence['live']=read('evidence/live-evaluation.json')
bundle={'context':CONTEXT,'baseline':baseline,'live':read('evidence/live-predictions.json'),'evidence':evidence}
(assets/'bundle.js').write_text('window.CLARITY_BUNDLE = '+json.dumps(bundle,ensure_ascii=True)+';\n')
shutil.copyfile(ROOT/'web/runtime.js',assets/'runtime.js')
shutil.copyfile(ROOT/'static/style.css',assets/'style.css')
html=(ROOT/'static/index.html').read_text().replace('href="/style.css"','href="./demo/style.css"').replace('<script src="/app.js" defer></script>','<script src="./demo/bundle.js" defer></script><script src="./demo/runtime.js" defer></script><script src="./demo/app.js" defer></script>')
html=html.replace('Local session · no saved reflections','Browser session · refresh resets changes').replace('<main id="main" tabindex="-1">','<main id="main" tabindex="-1"><div class="notice"><strong>GitHub Pages demo.</strong> Saved AI results + interactive rules-based reflections. Changes stay in this browser tab and reset on refresh. <a href="https://github.com/Frackss/ClarityLens">Source &amp; local live-AI setup</a></div>')
(out/'index.html').write_text(html)
(out/'.nojekyll').touch()
js=(ROOT/'static/app.js').read_text()
start=js.index('async function api(');end=js.index('\nfunction toast',start)
js=js[:start]+'async function api(path,data){return window.clarityDemo.api(path,data); }'+js[end:]
for old,new in {
 'This local prototype':'This browser demo',
 'raw reflections are never served':'newly entered reflections are never sent to a server',
 'until reset or shutdown':'until reset, refresh, or closing this tab',
 'Fixed themes; schema validation for live AI.':'Fixed themes; saved, schema-validated AI evaluation.',
 'Sensitive and injection cases withheld before AI calls.':'Sensitive and injection cases withheld from summaries.',
 'Localhost only; request-token and origin checks.':'Browser-only processing; no API key or live AI calls.',
 'Session labels cleared on shutdown or reset.':'Session labels cleared on refresh or reset.',
 'live only in server memory':'live only in this browser tab’s memory',
 'Start the local Python server, then reload. ':'Reload the demo. ',
 'Evaluated AI results · ':'Saved AI results · ',
 'Live ${esc(config.provider)} evaluation':'Recorded ${esc(config.provider)} evaluation',
}.items():js=js.replace(old,new)
(assets/'app.js').write_text(js)
print('GitHub Pages demo built in docs/ (no credentials, no external API calls).')
