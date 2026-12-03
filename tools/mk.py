# 5案の index.html を作る。python3 tools/mk.py（0/ は本番 live/index.html の写しを実データで動かす）
import re
HEAD='''<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><meta name="robots" content="noindex"><link rel="icon" href="../favicon.svg">
<title>案{n} {name} | タスクコックピット スマホ</title><link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..900&family=Noto+Sans+JP:wght@400;500;700;900&display=swap" rel="stylesheet"><link rel="stylesheet" href="../core.css"><style>{css}</style></head><body>
<script src="../data.js"></script><script>window.V={v}</script><script src="../core.js"></script></body></html>'''
A={}
# 1 一行に畳む: 1件=48px。記号・番号・題1行・時刻右端。押すと開く
A[1]=('1行に畳むリスト','''
.it{background:#fff;border-bottom:1px solid var(--line)}
.sum{display:grid;grid-template-columns:20px 52px minmax(0,1fr) 44px;gap:8px;align-items:center;min-height:48px;padding:0 12px}
.sum .n{font:700 13px Archivo;color:var(--mute)}.sum .tt{font:500 14px/1.3 "Noto Sans JP";white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.sum .tm{font:600 13px Archivo;text-align:right;color:var(--mute)}.st-fail .sum .tm{color:var(--fail)}.op{box-shadow:inset 4px 0 0 var(--c)}''',
'''{row:t=>`<button class="sum" aria-expanded="false">${g(t)}<span class="n tab">${E(no(t))}</span><span class="tt">${E(t.title)}</span><span class="tm tab">${tm(t.end||t.at)}</span></button>`}''')
# 2 カードのまま情報の段を固定: 1段目=番号・状態・担当・時刻／2段目=題2行／3段目=メモ＋成果物
A[2]=('カードの段を決める','''
#ls{padding:0 8px 16px}.gh{margin:0 -8px}
.it{background:#fff;border:1px solid var(--line);border-left:4px solid var(--c);margin-top:8px}
.sum{padding:10px 12px 0}
.l1{display:flex;align-items:center;gap:8px;font-size:13px}.l1 .n{font:800 15px Archivo}.l1 .who{color:var(--mute)}.l1 .tm{margin-left:auto;font:600 13px Archivo;color:var(--mute);white-space:nowrap}
.tt{font:700 15px/1.45 "Noto Sans JP";margin:6px 0 0;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.l3{display:flex;align-items:center;gap:12px;padding:0 12px;min-height:12px}.l3 .ds{flex:1;min-width:0;font-size:13px;color:var(--mute);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.op .l3 .ds{display:none}.op .l3{justify-content:flex-end}''',
'''{row:t=>`<button class="sum" aria-expanded="false"><span class="l1"><span class="n tab">${E(no(t))}</span>${pill(t)}<span class="who">${E(t.who)}</span><span class="tm tab">${tm(t.at)}${t.end?` → ${tm(t.end)}`:''}</span></span><span class="tt">${E(t.title)}</span></button><div class="l3"><span class="ds">${E(t.desc)}</span>${chain(t)}${lnk(t)}</div>`}''')
# 3 左レール: 番号と状態を左の柱に固定、右は題と1行の付帯情報
A[3]=('番号と状態を左の柱に','''
.it{background:linear-gradient(90deg,color-mix(in srgb,var(--c) 12%,#fff) 76px,#fff 76px);border-bottom:1px solid var(--line)}
.it{position:relative}.it::before{content:"";position:absolute;left:73px;top:0;bottom:0;width:3px;background:var(--c)}
.sum{display:grid;grid-template-columns:76px minmax(0,1fr);min-height:64px}
.rail{padding:10px 0 10px 8px;display:flex;flex-direction:column;gap:6px}
.rail .n{font:800 17px/1 Archivo;font-stretch:80%}.rail .s{display:flex;align-items:center;gap:3px;white-space:nowrap;font:700 12px/1.2 "Noto Sans JP"}.rail .g{width:16px;height:16px}
.bd{padding:10px 12px 8px}.tt{font:700 14px/1.45 "Noto Sans JP";display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.meta{display:flex;flex-wrap:wrap;column-gap:10px;padding-right:96px;font-size:12px;color:var(--mute);margin-top:4px}.meta .tab{font-size:13px}
.go{display:flex;justify-content:flex-end;gap:10px;align-items:center;position:absolute;right:12px;bottom:4px;padding:0;min-height:8px}
.det{margin-left:76px}''',
'''{row:t=>`<button class="sum" aria-expanded="false"><span class="rail"><span class="n tab">${E(no(t))}</span><span class="s">${g(t)}${ST[t.st].s}</span></span><span class="bd"><span class="tt">${E(t.title)}</span><span class="meta"><span>${E(t.who)}</span><span>投入 <b class="tab">${tm(t.at)}</b></span>${t.end?`<span>${endl(t)} <b class="tab">${tm(t.end)}</b></span>`:''}${chain(t)}</span></span></button><div class="go">${lnk(t)}</div>`}''')
# 4 表: 列見出し固定。番号列／内容列／時刻列を右端に縦揃え
A[4]=('時刻を右端に揃える表','''
.colh{position:sticky;top:var(--hh);z-index:3;display:grid;grid-template-columns:68px minmax(0,1fr) 60px;gap:8px;padding:6px 12px;background:var(--ink);color:#fff;font:700 12px "Noto Sans JP"}.colh span:last-child{text-align:right}
.gh{top:calc(var(--hh) + 30px)}
.it{background:#fff;border-bottom:1px solid var(--line)}
.sum{display:grid;grid-template-columns:68px minmax(0,1fr) 60px;gap:8px;padding:8px 12px 0;min-height:44px}
.c1 .n{display:block;font:800 15px/1.2 Archivo}.c1 .s{display:flex;gap:3px;white-space:nowrap;align-items:center;font:700 12px/1.3 "Noto Sans JP";color:var(--c);margin-top:3px}.st-ask .c1 .s{color:#8A5F00}.st-wait .c1 .s{color:var(--mute)}.c1 .g{width:16px;height:16px;font-size:12px}
.c2 .tt{display:block;font:500 14px/1.4 "Noto Sans JP";white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.c2 .who{display:block;font-size:12px;color:var(--mute);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.c3{text-align:right;font:600 13px/1.4 Archivo}.c3 small{display:block;font:600 13px/1.4 Archivo;color:var(--done)}.st-fail .c3 small{color:var(--fail)}.c3 small::before{content:"→ ";color:var(--mute)}
.row2{display:flex;justify-content:flex-end;gap:10px;align-items:center;padding:0 12px 0 88px;margin-top:-4px;min-height:8px}''',
'''{group:(k,n)=>`<h2 class="gh" style="--c:var(--${k})"><span class="g">${ST[k].g}</span>${ST[k].l}<i>${n}</i></h2>`,row:t=>`<button class="sum" aria-expanded="false"><span class="c1"><span class="n tab">${E(no(t))}</span><span class="s">${g(t)}${ST[t.st].s}</span></span><span class="c2"><span class="tt">${E(t.title)}</span><span class="who">${E(t.who)}${t.desc?'・'+E(t.desc):''}</span></span><span class="c3 tab">${tm(t.at)}${t.end?`<small>${tm(t.end)}</small>`:''}</span></button><div class="row2">${chain(t)}${lnk(t)}</div>`}''')
# 5 判断待ちだけ大きく: 判断待ち・失敗は全文カード、実行中・待ちは2行、完了は1行で30件まで
A[5]=('判断待ちだけ大きく','''
.it{background:#fff;border-bottom:1px solid var(--line)}
.big{margin:8px;border:2px solid var(--ink);border-top:6px solid var(--c)}
.big .sum{padding:12px 12px 0}.big .l1{display:flex;align-items:center;gap:8px;font-size:13px}.big .n{font:800 20px/1 Archivo}.big .who{color:var(--mute)}.big .tm{margin-left:auto;font:600 13px Archivo;color:var(--mute)}
.big .tt{display:block;font:700 16px/1.5 "Noto Sans JP";margin:8px 0 2px}.big .ds{display:block;font-size:13px;color:var(--mute)}
.big .go{display:flex;justify-content:space-between;align-items:center;padding:4px 12px 8px}.big .go .lk{background:var(--ink);color:#fff;padding:0 16px;margin-left:auto}.big .go .lk u{border-color:#fff}
.mid .sum{display:grid;grid-template-columns:20px minmax(0,1fr) auto;gap:4px 8px;padding:10px 12px 0;align-items:start}.mid .tt{font:700 14px/1.4 "Noto Sans JP";display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}.mid .tm{font:600 13px Archivo;color:var(--mute)}.mid .sub{grid-column:2/4;font-size:12px;color:var(--mute)}
.mid .go{display:flex;justify-content:flex-end;padding:0 12px;margin-top:-4px;min-height:8px}
.sm .sum{display:grid;grid-template-columns:20px 48px minmax(0,1fr) 44px;gap:8px;align-items:center;min-height:44px;padding:0 12px}.sm .n{font:700 12px Archivo;color:var(--mute)}.sm .tt{font-size:13px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;color:var(--mute)}.sm .tm{font:600 12px Archivo;color:var(--mute);text-align:right}
.big.op .ds{display:none}
.gh.small{font-size:12px;color:var(--mute)}''',
'''{cls:t=>t.st==='ask'||t.st==='fail'?'big':t.st==='done'?'sm':'mid',list:a=>{let h='',last='',k=0;a.forEach(t=>{if(t.st!==last){last=t.st;k=0;h+=`<h2 class="gh ${t.st==='done'?'small':''}" style="--c:var(--${t.st})"><span class="g">${ST[t.st].g}</span>${ST[t.st].l}<i>${C[t.st]}</i></h2>`}
 if(t.st==='done'&&++k>30&&!window.SHOWALL){if(k===31)h+=`<button class="more">完了の残り ${C.done-30}件を表示</button>`;return}h+=wrap(t)});return h},
row:t=>{const z=t.st==='ask'||t.st==='fail'?'big':t.st==='done'?'sm':'mid';
 if(z==='big')return `<button class="sum" aria-expanded="false"><span class="l1"><span class="n tab">${E(no(t))}</span>${pill(t)}<span class="who">${E(t.who)}</span><span class="tm tab">${tm(t.at)}${t.end?` → ${tm(t.end)}`:''}</span></span><span class="tt">${E(t.title)}</span><span class="ds">${E(t.desc)}</span></button><div class="go">${chain(t)}${lnk(t)}</div>`.replace('class="sum"','class="sum" data-z="big"');
 if(z==='mid')return `<button class="sum" aria-expanded="false">${g(t)}<span class="tt">${E(t.title)}</span><span class="tm tab">${tm(t.at)}</span><span class="sub">${E(no(t))}・${ST[t.st].s}・${E(t.who)}</span></button><div class="go">${lnk(t)}</div>`;
 return `<button class="sum" aria-expanded="false">${g(t)}<span class="n tab">${E(no(t))}</span><span class="tt">${E(t.title)}</span><span class="tm tab">${tm(t.end)}</span></button>`}}''')
import os
for n,(name,css,v) in A.items():
  open(f'{n}/index.html','w').write(HEAD.format(n=n,name=name,css=css,v=v))
# 案4は列見出しを差し込む
p=open('4/index.html').read().replace('<script src="../core.js"></script>','<script src="../core.js"></script><script>document.getElementById("hd").insertAdjacentHTML("afterend","<div class=colh aria-hidden=true><span>番号・状態</span><span>内容・担当</span><span>投入→完了</span></div>")</script>')
open('4/index.html','w').write(p)
# 0 現状: 本番のページをそのまま、data.json の代わりに写しを読む
s=open('/Users/yuki/mina-task-cockpit-01/live/index.html').read()
s=s.replace('href="base.css"','href="../base0.css"').replace('href="favicon.svg"','href="../favicon.svg"')
s=s.replace("const d=await (await fetch('data.json',{cache:'no-store'})).json();","const d=window.SNAP;")
s=s.replace('<script>\nwindow.ST','<script src="../data.js"></script><script>\nwindow.ST',1)
assert 'window.SNAP' in s and '../data.js' in s
open('0/index.html','w').write(s)
print('ok')
