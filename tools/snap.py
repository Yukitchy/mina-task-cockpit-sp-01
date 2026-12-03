# コックピットの実データ（data.json を手元に落としたもの）を写して data.js にする。社内リンクは # に置き換え。python3 tools/snap.py data.json
import json,re,sys,urllib.request
d=json.load(open(sys.argv[1]))
PRIV=re.compile(r'https?://(100\.\d+|localhost|127\.|192\.168)\S*')
for t in d['tasks']:
  for k in ('title','desc'):t[k]=PRIV.sub('（社内画面）',t.get(k) or '')
  if t.get('link') and (PRIV.match(t['link']) or not t['link'].startswith('https://')):t['link']='#'
  t.pop('id',None)
open('data.js','w').write('// '+d['at']+' 時点のタスクコックピット実データの写し（tools/snap.py）\nwindow.SNAP='+json.dumps(d,ensure_ascii=False)+';\n')
assert not PRIV.search(open('data.js').read())
print(d['at'],len(d['tasks']))
