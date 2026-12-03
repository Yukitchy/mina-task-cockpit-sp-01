# 見比べボードと OGP を作る。python3 tools/board.py（先に node tools/check.js で shots/ を撮る）
import html,json
from PIL import Image,ImageDraw
U='https://yukitchy.github.io/mina-task-cockpit-sp-01/'
M={int(k):v for k,v in json.load(open('shots/m.json')).items()}
og=Image.new('RGB',(1200,630),'#F3F1EC');dr=ImageDraw.Draw(og)
F=lambda z:__import__('PIL.ImageFont',fromlist=['x']).truetype('/System/Library/Fonts/ヒラギノ角ゴシック W8.ttc',z)
dr.text((40,34),'タスクコックピット スマホ配置 5案',font=F(46),fill='#151413');dr.text((40,98),'今  と  案1〜5（実データ259件・幅390px）',font=F(22),fill='#5F5A52')
for i,n in enumerate(range(6)):
  im=Image.open(f'shots/{n}-sp.png').convert('RGB');im=im.resize((182,round(im.height*182/im.width))).crop((0,0,182,440))
  x=22+i*195;dr.rectangle((x-2,148,x+183,590),fill='#151413');og.paste(im,(x,150))
  dr.text((x+4,596),'今' if n==0 else f'案{n}',font=F(22),fill='#2F7D32' if n else '#C81E1E')
og.save('shots/og.jpg',quality=85)
for n in range(6):Image.open(f'shots/{n}-sp.png').convert('RGB').save(f'shots/{n}-sp.jpg',quality=82)
A=[
(1,'1行に畳むリスト','1件を高さ48pxの1行にしました。左から状態の記号、番号、題、時刻。題は1行で切り、押すとその場で開いて全文・メモ・担当・投入/完了・成果物が出ます。','一覧の全体を眺めたい時。いちばん多く入る'),
(2,'カードの段を決める','今のカードの形は残して、中の並びを3段に固定しました。1段目に番号・状態・担当・時刻、2段目に題（2行まで）、3段目にメモと成果物リンク。散らかっていた情報の置き場所が毎回同じになります。','今の見た目から大きく変えたくない時'),
(3,'番号と状態を左の柱に','左に幅76pxの柱を立て、番号と状態を縦に固定しました。柱は状態の色で薄く塗ってあるので、指でスクロールしても境目が分かります。右は題2行と、担当・投入・完了の1行。','番号で会話することが多い時'),
(4,'時刻を右端に揃える表','番号・内容・時刻の3列の表にしました。列見出しは上に貼りつき、時刻は右端で縦に揃うので「いつ入っていつ終わったか」を上下に読み比べられます。','時刻で進み具合を追いたい時'),
(5,'判断待ちだけ大きく','判断待ちと失敗は全文を見せる大きいカードにして、成果物のボタンも大きくしました。実行中と待ちは2行、完了は1行で30件まで見せ、残りはボタンで出します。','朝に「自分が何をすればいいか」だけ見たい時'),
]
E=html.escape;h0=M[0]['first']
cards=''.join(f'''<article><div class="tx"><div class="h"><b>{n}</b><h2>{E(t)}</h2></div><p>{E(d)}</p>
<dl><dt>1画面</dt><dd><b>{M[n]['vis']}件</b>入る（今は{M[0]['vis']}件）</dd><dt>先頭1件</dt><dd>高さ {M[n]['first']}px（今は{h0}px）</dd><dt>向き</dt><dd>{E(u)}</dd></dl>
<a class="op" href="{n}/" target="_blank" rel="noopener">案{n}を全画面で開く →</a></div>
<div class="ph"><iframe src="{n}/" title="案{n} {E(t)}" loading="lazy"></iframe></div></article>''' for n,t,d,u in A)
open('index.html','w').write(f'''<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex">
<title>タスクコックピット スマホ配置5案 | 見比べボード</title>
<meta property="og:title" content="タスクコックピット スマホ配置5案"><meta property="og:description" content="スマホで1画面に3件しか入らなかったタスク一覧を、実データのまま5通りに並べ替えた見比べボード。">
<meta property="og:type" content="website"><meta property="og:url" content="{U}"><meta property="og:image" content="{U}shots/og.jpg"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="favicon.svg">
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..900&family=Noto+Sans+JP:wght@400;500;700;900&display=swap" rel="stylesheet">
<style>*{{box-sizing:border-box}}body{{margin:0;background:#F3F1EC;color:#151413;font:15px/1.7 "Noto Sans JP",sans-serif}}
.w{{max-width:1180px;margin:0 auto;padding:0 20px}}
header{{display:grid;grid-template-columns:150px 1fr;gap:26px;align-items:end;padding:30px 0 22px;border-bottom:4px solid #151413}}
header img{{width:150px;display:block}}.tag{{display:inline-block;background:#151413;color:#fff;font:700 12px/1 "Noto Sans JP";padding:6px 9px;letter-spacing:.06em}}
h1{{font:900 clamp(26px,4.4vw,40px)/1.2 "Noto Sans JP";margin:10px 0 12px}}
.say{{background:#fff;border:2px solid #151413;padding:14px 18px;max-width:860px;position:relative;margin:0}}
.say::before{{content:"";position:absolute;left:-12px;bottom:22px;border:10px solid transparent;border-right-color:#151413;border-left:0}}
.rule{{display:grid;grid-template-columns:repeat(3,1fr);gap:0 28px;padding:24px 0;border-bottom:1px solid #151413}}.rule h3{{grid-column:1/-1;font:900 18px "Noto Sans JP";margin:0 0 10px}}
.rule div{{border-top:2px solid #151413;padding-top:8px;font-size:14px}}.rule b{{display:block;font-size:13px;color:#2F7D32}}.rule p{{margin:4px 0 0}}.rule s{{color:#77716A}}
.now{{display:grid;grid-template-columns:1fr 390px;gap:36px;padding:28px 0;border-bottom:1px solid #151413}}.now h2{{font-size:20px;margin:0 0 8px}}.now img{{width:390px;border:2px solid #151413;border-radius:24px;display:block}}
article{{display:grid;grid-template-columns:1fr 394px;gap:40px;padding:40px 0;border-bottom:1px solid #151413;align-items:start}}
.h{{display:flex;gap:14px;align-items:flex-end;margin-bottom:12px}}.h b{{font:900 72px/.8 Archivo;font-stretch:62%;color:#2F7D32}}
h2{{font:900 22px/1.3 "Noto Sans JP";margin:0}}.tx>p{{margin:0 0 14px}}
dl{{display:grid;grid-template-columns:70px 1fr;gap:6px 12px;margin:0 0 18px;font-size:14px;border-top:2px solid #151413;padding-top:12px}}dt{{font-weight:700;color:#2F7D32}}dd{{margin:0}}
.op{{display:block;text-align:center;background:#151413;color:#fff;text-decoration:none;font-weight:700;padding:14px}}.op:hover{{background:#2F7D32}}
.ph{{border:2px solid #151413;border-radius:28px;overflow:hidden;background:#fff;width:394px}}.ph iframe{{display:block;width:390px;height:780px;border:0}}
.notes{{padding:24px 0 60px;font-size:14px}}.notes h3{{font:900 16px "Noto Sans JP";margin:0 0 8px}}.notes ul{{margin:0;padding-left:1.2em}}
@media(max-width:900px){{article,.now{{grid-template-columns:1fr}}.rule{{grid-template-columns:1fr}}header{{display:block}}header img{{width:84px;float:left;margin:0 14px 6px 0}}.say{{clear:both;margin-top:14px}}.say::before{{display:none}}.ph{{width:100%;max-width:394px}}.ph iframe{{width:100%;height:640px}}.now img{{width:100%;max-width:390px}}}}
</style></head><body><div class="w">
<header><img src="mina.webp" alt="赤瀬ミナ"><div><span class="tag">デザインコンサル 赤瀬ミナ</span><h1>タスクコックピット スマホ配置 5案</h1>
<p class="say">今のスマホ表示は、1画面に丸ごと入るタスクが{M[0]['vis']}件だけでした。題が3行に折れる、絞り込みが2段に割れる、番号・状態・担当・時刻・リンクの置き場所が行ごとにばらつく、の3つが原因です。今回は ui-ux-pro-max の決まりを先に引いて、それに沿って5通りに並べ替えました。中身は {E(json.load(open('shots/m.json')) and '12/04 08:08')} 時点の本物のタスク259件です。各案の枠はスマホと同じ幅390pxで、そのまま押せます。番号で教えてください。</p></div></header>
<section class="rule"><h3>スキルが出した決まりと、5案での使い方</h3>
<div><b>型: Minimalism &amp; Swiss／密度 8（4px刻み・余白8〜32）</b><p>飾りを足さず、線と文字の太さだけで段を付けた。余白は4の倍数だけ。</p></div>
<div><b>押せる所は44px以上</b><p>絞り込み・行・検索ボタンは44〜52px。成果物リンクは見た目36pxで、押せる範囲を44pxに広げた。</p></div>
<div><b>絞り込みは切らずに収める</b><p>「1段に押し込んで隠す」は禁止とあったので、6等分の1段（数字が上・名前が下）にした。2段割れも横スクロールもなし。</p></div>
<div><b>長い題は省略＋開ける道を必ず残す</b><p>題は1〜2行で切り、行を押すと全文・メモ・担当・投入/完了・成果物が開く。番号で探した時も自動で開く。</p></div>
<div><b>数字は等幅・状態は色だけにしない</b><p>番号と時刻は等幅数字で縦に揃う。状態は色＋記号（! × ● ○ ✓）＋言葉の3つで出す。</p></div>
<div><b>動きは控えめ・12px未満の文字なし</b><p>実行中の点滅だけ残し、動きを減らす設定では止める。全案で12px未満の文字は0。</p></div>
<div><b>使わなかった提案</b><p><s>配色 ティール＋オレンジ</s> → コックピットの状態色（黄・赤・青・灰・緑）を守った。<s>本文 Playfair Display</s> → 明朝調の装飾書体で一覧に合わないため、今の Noto Sans JP と Archivo のまま。</p></div>
<div><b>スマホ幅390pxで実測</b><p>Chrome で全案、横はみ出し・JSエラー・押せる高さ・絞り込み・番号検索を確かめ、iPhone の WebKit でも表示とエラーを見た。</p></div>
<div><b>情報は減らしていない</b><p>番号・内容・状態・担当・投入・完了・成果物・続き先、絞り込み6つ、番号検索。全部どの案にもある。</p></div></section>
<section class="now"><div><h2>今の表示（比較用）</h2><p>1画面に丸ごと入るのは {M[0]['vis']}件、先頭の1件で高さ {h0}px。絞り込みは2段に割れています。<a href="0/" target="_blank" rel="noopener">今の表示を開く</a></p></div><img src="shots/0-sp.jpg" alt="今のスマホ表示"></section>
<main>{cards}</main>
<div class="notes"><h3>共通の決まりごと</h3><ul><li>どの案も上の帯（名前・番号検索・絞り込み）は同じで、下の一覧の並べ方だけが違います。</li><li>データは写しなので自動更新はしません。社内画面へのリンクは公開ページから外しています。</li><li>PC表示は今のまま。選ばれた案をスマホ幅（760px以下）にだけ本番へ移します。</li></ul></div>
</div></body></html>''')
print('ok',M)
