# -*- coding: utf-8 -*-
"""第08回 有意水準の節の図2点（他の図は make_svg_08.py）。
統計学Ⅰ 第8回 有意水準の節に入れる図を2点つくる。
色の約束（本文のCSSクラスと一致させる）:
  棄却域 = #c62828 赤 / 採択域 = #5c6bc0 藍 / 臨界値 = #ef6c00 橙 / 信頼区間 = #00897b 緑青
中立な線と文字は currentColor（ダークモード対応）。
"""
import os
from scipy import stats

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out')

FONT = "system-ui,-apple-system,'Hiragino Sans','Yu Gothic',Meiryo,sans-serif"
# 本文の .ck-* と同じ CSS 変数を使う（docs/stylesheets/colorkey.css）。
# こうしておくとダークモードで図と本文の色がずれない。CSS が落ちたとき用に既定値も書く。
REJ  = "var(--ck-rej,#c62828)"   # 棄却域・第一種の誤り
ACC  = "var(--ck-acc,#5c6bc0)"   # 採択域・第二種の誤り
CRIT = "var(--ck-crit,#ef6c00)"  # 臨界値 t*
CI   = "var(--ck-ci,#00897b)"    # 信頼区間
DF = 60
TC = stats.t.ppf(0.975, DF)          # 2.0003

def curve_pts(x0, x1, X, Y, n=400):
    """t密度の折れ線を (sx, sy) の列で返す"""
    pts = []
    for i in range(n + 1):
        t = x0 + (x1 - x0) * i / n
        pts.append((X(t), Y(stats.t.pdf(t, DF))))
    return pts

def path_from(pts, close_at=None):
    d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    if close_at is not None:
        d += f" L{pts[-1][0]:.1f},{close_at:.1f} L{pts[0][0]:.1f},{close_at:.1f} Z"
    return d

# ============================================================ 図1
W, H = 720, 360
L, R, TOP, BASE = 62, 672, 62, 272
def X1(t): return L + (t + 4.2) / 8.4 * (R - L)
PKMAX = stats.t.pdf(0, DF)
def Y1(d): return BASE - d / PKMAX * (BASE - TOP)

acc = path_from(curve_pts(-TC, TC, X1, Y1), BASE)
lt  = path_from(curve_pts(-4.2, -TC, X1, Y1), BASE)
rt  = path_from(curve_pts(TC, 4.2, X1, Y1), BASE)
cv  = path_from(curve_pts(-4.2, 4.2, X1, Y1))

s = []
A = s.append
A(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-labelledby="alt ald" '
  f'style="width:100%;height:auto;max-width:{W}px;display:block;margin:0.9em auto" font-family="{FONT}" font-size="13">')
A('<title id="alt">有意水準 α は、t の分布の上に引いた1本の線である</title>')
A('<desc id="ald">帰無仮説が正しいときの t の分布（自由度60）。中央の藍色の部分が採択域で面積は 1 − α = 95%。'
  '両端の赤い部分が棄却域で、面積は左右それぞれ α/2 = 2.5%、合わせて α = 5%。'
  'その境目が橙色の縦線で、臨界値 t* = ±2.00 である。'
  '有意水準 α は確率（赤い部分の面積）、棄却域はその面積が占める範囲、臨界値はその境目の座標で、3つは同じ1本の線を言い換えたものである。</desc>')
A(f'<text x="0" y="22" font-size="13.5" font-weight="bold" fill="currentColor">有意水準 α・棄却域・臨界値は、同じ1本の線である</text>')
# 塗り
A(f'<path d="{acc}" fill="{ACC}" fill-opacity="0.16" stroke="none"/>')
A(f'<path d="{lt}" fill="{REJ}" fill-opacity="0.80" stroke="none"/>')
A(f'<path d="{rt}" fill="{REJ}" fill-opacity="0.80" stroke="none"/>')
A(f'<path d="{cv}" fill="none" stroke="{ACC}" stroke-width="2"/>')
# 軸
A(f'<line x1="{L-6}" y1="{BASE}" x2="{R+6}" y2="{BASE}" stroke="currentColor" stroke-width="1" stroke-opacity="0.55"/>')
for t in (-4, -3, -2, -1, 0, 1, 2, 3, 4):
    A(f'<line x1="{X1(t):.1f}" y1="{BASE}" x2="{X1(t):.1f}" y2="{BASE+5}" stroke="currentColor" stroke-opacity="0.45"/>')
    A(f'<text x="{X1(t):.1f}" y="{BASE+20}" font-size="11" text-anchor="middle" fill="currentColor" fill-opacity="0.75">{t}</text>')
A(f'<text x="{R+6}" y="{BASE+38}" font-size="11.5" text-anchor="end" fill="currentColor" fill-opacity="0.75">検定統計量 t</text>')
# 臨界値
for sgn, lab in ((-1, "−t* = −2.00"), (1, "+t* = +2.00")):
    x = X1(sgn * TC)
    A(f'<line x1="{x:.1f}" y1="{TOP-6}" x2="{x:.1f}" y2="{BASE}" stroke="{CRIT}" stroke-width="2" stroke-dasharray="5 3"/>')
    A(f'<text x="{x:.1f}" y="{TOP-12}" font-size="12" font-weight="bold" text-anchor="middle" fill="{CRIT}">{lab}</text>')
A(f'<text x="{X1(0):.1f}" y="{TOP-12}" font-size="12" font-weight="bold" text-anchor="middle" fill="{CRIT}">臨界値</text>')
# ラベル
A(f'<text x="{X1(0):.1f}" y="{Y1(PKMAX*0.42):.1f}" font-size="13" font-weight="bold" text-anchor="middle" fill="{ACC}">採択域</text>')
A(f'<text x="{X1(0):.1f}" y="{Y1(PKMAX*0.42)+18:.1f}" font-size="12" text-anchor="middle" fill="{ACC}">面積 1 − α = 95%</text>')
# 棄却域の引き出し線
for sgn, ax in ((-1, X1(-3.3)), (1, X1(3.3))):
    xt = X1(sgn * 2.45)
    A(f'<line x1="{ax:.1f}" y1="{BASE-52}" x2="{xt:.1f}" y2="{BASE-5}" stroke="{REJ}" stroke-width="1.2" stroke-opacity="0.8"/>')
    A(f'<text x="{ax:.1f}" y="{BASE-66}" font-size="13" font-weight="bold" text-anchor="middle" fill="{REJ}">棄却域</text>')
    A(f'<text x="{ax:.1f}" y="{BASE-50}" font-size="12" text-anchor="middle" fill="{REJ}">面積 α/2 = 2.5%</text>')
A(f'<text x="{(L+R)/2:.1f}" y="{BASE+56}" font-size="12.5" text-anchor="middle" fill="currentColor" fill-opacity="0.9">'
  f'両端あわせて <tspan fill="{REJ}" font-weight="bold">α = 5%</tspan>'
  f'　／　p値は、観測した t より外側の面積</text>')
A('</svg>')
open(os.path.join(OUT,'08_alpha.svg'), 'w').write("".join(s).replace("*", "&#42;"))
print('out/08_alpha.svg', len("".join(s)), 'bytes  t*=', round(TC, 4))

# ============================================================ 図2
W2, H2 = 720, 528
L2, R2 = 70, 664
def X2(t): return L2 + (t + 5.6) / 11.2 * (R2 - L2)
Y_A, Y_B, AX_D = 104, 170, 234
TOP2, BASE2 = 300, 448
def Y2(d): return BASE2 - d / PKMAX * (BASE2 - TOP2)
tA, tB = 3.0, 1.5

acc2 = path_from(curve_pts(-TC, TC, X2, Y2), BASE2)
lt2  = path_from(curve_pts(-4.6, -TC, X2, Y2), BASE2)
rt2  = path_from(curve_pts(TC, 4.6, X2, Y2), BASE2)
cv2  = path_from(curve_pts(-4.6, 4.6, X2, Y2))

q = []
B = q.append
B(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W2} {H2}" role="img" aria-labelledby="eqt eqd" '
  f'style="width:100%;height:auto;max-width:{W2}px;display:block;margin:0.9em auto" font-family="{FONT}" font-size="13">')
B('<title id="eqt">区間が0を含まないことと、t が棄却域に入ることは同じ</title>')
B('<desc id="eqd">上段は2群の平均の差の95%信頼区間を2通り描いたもの。'
  'ケースAは区間が丸ごと0より右にあり0を含まない。ケースBは区間が0をまたいでいる。'
  '下段は帰無仮説が正しいときの t の分布で、中央の藍色が採択域、両端の赤が棄却域、境目の橙色の縦線が臨界値 ±2.00 である。'
  'ケースAの t は3.0で棄却域に入り、ケースBの t は1.5で採択域に入る。'
  '区間の半幅と、0から臨界値までの距離は、どちらも t* × SE で同じ長さである。'
  'だから「区間が0を含まない」と「t が臨界値を越える」は、同時に起こる。</desc>')
B('<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">'
  f'<path d="M0,1 L9,5 L0,9 z" fill="{CRIT}"/></marker></defs>')
B(f'<text x="0" y="20" font-size="13.5" font-weight="bold" fill="currentColor">同じ1本の線を、区間で見るか t で見るか</text>')

# 0 と 臨界値 の縦線（上下段を貫く）
B(f'<line x1="{X2(0):.1f}" y1="56" x2="{X2(0):.1f}" y2="{BASE2}" stroke="currentColor" stroke-width="1.6" stroke-dasharray="4 3" stroke-opacity="0.6"/>')
for sgn in (-1, 1):
    B(f'<line x1="{X2(sgn*TC):.1f}" y1="56" x2="{X2(sgn*TC):.1f}" y2="{BASE2}" stroke="{CRIT}" stroke-width="1.8" stroke-dasharray="5 3"/>')
B(f'<text x="{X2(0):.1f}" y="48" font-size="12" font-weight="bold" text-anchor="middle" fill="currentColor">差 0</text>')
B(f'<text x="{X2(TC):.1f}" y="48" font-size="12" font-weight="bold" text-anchor="middle" fill="{CRIT}">+t*</text>')
B(f'<text x="{X2(-TC):.1f}" y="48" font-size="12" font-weight="bold" text-anchor="middle" fill="{CRIT}">−t*</text>')

def arrow(y, a, b, label, ly):
    B(f'<line x1="{X2(a):.1f}" y1="{y}" x2="{X2(b):.1f}" y2="{y}" stroke="{CRIT}" stroke-width="1.5" '
      f'marker-start="url(#ah)" marker-end="url(#ah)"/>')
    B(f'<text x="{X2((a+b)/2):.1f}" y="{ly}" font-size="11.5" font-weight="bold" text-anchor="middle" fill="{CRIT}">{label}</text>')

# 上段：信頼区間
B(f'<text x="0" y="78" font-size="12.5" font-weight="bold" fill="{CI}">① 2群の平均の差の 95%信頼区間</text>')
def bar(y, c, col, lab, verdict, vcol):
    lo, hi = c - TC, c + TC
    B(f'<line x1="{X2(lo):.1f}" y1="{y}" x2="{X2(hi):.1f}" y2="{y}" stroke="{col}" stroke-width="7" stroke-opacity="0.42"/>')
    for e in (lo, hi):
        B(f'<line x1="{X2(e):.1f}" y1="{y-9}" x2="{X2(e):.1f}" y2="{y+9}" stroke="{col}" stroke-width="2.4"/>')
    B(f'<circle cx="{X2(c):.1f}" cy="{y}" r="5" fill="{col}"/>')
    B(f'<text x="{L2-12}" y="{y+5}" font-size="13" font-weight="bold" text-anchor="end" fill="currentColor">{lab}</text>')
    B(f'<text x="{X2(c):.1f}" y="{y-18}" font-size="12.5" font-weight="bold" text-anchor="middle" fill="{vcol}">{verdict}</text>')
bar(Y_A, tA, CI, "A", "区間が 0 を含まない → 有意", REJ)
bar(Y_B, tB, CI, "B", "区間が 0 をまたぐ → 有意でない", ACC)
arrow(Y_A + 20, tA, tA + TC, "区間の半幅 = t*×SE", Y_A + 34)
arrow(Y_B + 32, 0, TC, "0 から臨界値まで = t*×SE（同じ長さ）", Y_B + 46)
B(f'<line x1="{L2-6}" y1="{AX_D}" x2="{R2+6}" y2="{AX_D}" stroke="currentColor" stroke-opacity="0.55"/>')
B(f'<text x="{R2+6}" y="{AX_D+17}" font-size="11.5" text-anchor="end" fill="currentColor" fill-opacity="0.75">平均の差（x̄₁ − x̄₂）</text>')

# 下段：t の分布
B(f'<text x="0" y="{TOP2-22}" font-size="12.5" font-weight="bold" fill="{ACC}">② 帰無仮説が正しいときの t の分布</text>')
B(f'<path d="{acc2}" fill="{ACC}" fill-opacity="0.16" stroke="none"/>')
B(f'<path d="{lt2}" fill="{REJ}" fill-opacity="0.80" stroke="none"/>')
B(f'<path d="{rt2}" fill="{REJ}" fill-opacity="0.80" stroke="none"/>')
B(f'<path d="{cv2}" fill="none" stroke="{ACC}" stroke-width="2"/>')
B(f'<line x1="{L2-6}" y1="{BASE2}" x2="{R2+6}" y2="{BASE2}" stroke="currentColor" stroke-opacity="0.55"/>')
for t in (-4, -3, -2, -1, 0, 1, 2, 3, 4):
    B(f'<line x1="{X2(t):.1f}" y1="{BASE2}" x2="{X2(t):.1f}" y2="{BASE2+5}" stroke="currentColor" stroke-opacity="0.45"/>')
    B(f'<text x="{X2(t):.1f}" y="{BASE2+20}" font-size="11" text-anchor="middle" fill="currentColor" fill-opacity="0.75">{t}</text>')
B(f'<text x="{R2+6}" y="{BASE2+38}" font-size="11.5" text-anchor="end" fill="currentColor" fill-opacity="0.75">検定統計量 t</text>')
B(f'<text x="{X2(0):.1f}" y="{Y2(PKMAX*0.5):.1f}" font-size="12.5" font-weight="bold" text-anchor="middle" fill="{ACC}">採択域 1−α</text>')
for t in (3.6, -3.6):
    B(f'<text x="{X2(t):.1f}" y="{BASE2-46}" font-size="12.5" font-weight="bold" text-anchor="middle" fill="{REJ}">棄却域 α/2</text>')
for t, col in ((tA, REJ), (tB, ACC)):
    B(f'<line x1="{X2(t):.1f}" y1="{AX_D}" x2="{X2(t):.1f}" y2="{BASE2}" stroke="{col}" stroke-width="1.4" stroke-dasharray="3 3" stroke-opacity="0.65"/>')
    B(f'<circle cx="{X2(t):.1f}" cy="{BASE2}" r="5.5" fill="{col}"/>')
B(f'<text x="{X2(tA)+30:.1f}" y="{BASE2-14}" font-size="12" font-weight="bold" text-anchor="middle" fill="{REJ}">A: t = 3.0</text>')
B(f'<text x="{X2(tB)-34:.1f}" y="{BASE2-14}" font-size="12" font-weight="bold" text-anchor="middle" fill="{ACC}">B: t = 1.5</text>')
B(f'<text x="{(L2+R2)/2:.1f}" y="{H2-16}" font-size="12.5" text-anchor="middle" fill="currentColor" fill-opacity="0.9">'
  f'<tspan font-weight="bold">半幅と「0から臨界値まで」が同じ長さ</tspan>だから、'
  f'「区間が 0 を含まない」と「t が <tspan fill="{CRIT}" font-weight="bold">t*</tspan> を越える」は同時に起こる</text>')
B('</svg>')
open(os.path.join(OUT,'08_equiv.svg'), 'w').write("".join(q).replace("*", "&#42;"))
print('out/08_equiv.svg', len("".join(q)), 'bytes')


# ============================================================ 図3
# 立教「リサーチ方法論2」第9回 スライド7〜10 の見せ方を借りる。
# 1枚の分布に、検定での名前（棄却域・採択域・臨界値）と
# 区間推定での名前（信頼係数・信頼区間・信頼限界）を両方つける。
W3, H3 = 720, 430
L3, R3 = 70, 664
def X3(t): return L3 + (t + 4.2) / 8.4 * (R3 - L3)
TOP3, BASE3 = 96, 262
def Y3(d): return BASE3 - d / PKMAX * (BASE3 - TOP3)

acc3 = path_from(curve_pts(-TC, TC, X3, Y3), BASE3)
lt3  = path_from(curve_pts(-4.2, -TC, X3, Y3), BASE3)
rt3  = path_from(curve_pts(TC, 4.2, X3, Y3), BASE3)
cv3  = path_from(curve_pts(-4.2, 4.2, X3, Y3))

r = []
C = r.append
C(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W3} {H3}" role="img" aria-labelledby="twt twd" '
  f'style="width:100%;height:auto;max-width:{W3}px;display:block;margin:0.9em auto" font-family="{FONT}" font-size="13">')
C('<title id="twt">同じ1枚の絵に、検定の名前と区間推定の名前が両方ついている</title>')
C('<desc id="twd">1つの分布の上側に検定での呼び方、下側に区間推定での呼び方を並べた図。'
  'まん中の面積95%の部分は、検定では採択域、区間推定では信頼係数95%の範囲すなわち信頼区間である。'
  '両端の赤い部分は合わせて面積5%で、検定では棄却域、これが有意水準にあたる。'
  'その境目は、検定では臨界値、区間推定では下方信頼限界・上方信頼限界と呼ぶ。'
  '名前が2組あるだけで、絵は1枚しかない。</desc>')
C(f'<text x="0" y="20" font-size="13.5" font-weight="bold" fill="currentColor">同じ1枚の絵に、2組の名前がついているだけ</text>')
C(f'<text x="0" y="44" font-size="12.5" font-weight="bold" fill="currentColor" fill-opacity="0.85">▲ 検定での呼び方</text>')
C(f'<path d="{acc3}" fill="{ACC}" fill-opacity="0.16" stroke="none"/>')
C(f'<path d="{lt3}" fill="{REJ}" fill-opacity="0.80" stroke="none"/>')
C(f'<path d="{rt3}" fill="{REJ}" fill-opacity="0.80" stroke="none"/>')
C(f'<path d="{cv3}" fill="none" stroke="{ACC}" stroke-width="2"/>')
for sgn in (-1, 1):
    C(f'<line x1="{X3(sgn*TC):.1f}" y1="{TOP3-34}" x2="{X3(sgn*TC):.1f}" y2="{BASE3+86}" stroke="{CRIT}" stroke-width="1.8" stroke-dasharray="5 3"/>')
C(f'<text x="{X3(0):.1f}" y="{TOP3-18}" font-size="12.5" font-weight="bold" text-anchor="middle" fill="{ACC}">採択域（面積 95%）</text>')
for t, lab in ((-3.25, "棄却域"), (3.25, "棄却域")):
    C(f'<text x="{X3(t):.1f}" y="{BASE3-62}" font-size="12.5" font-weight="bold" text-anchor="middle" fill="{REJ}">{lab}</text>')
    C(f'<text x="{X3(t):.1f}" y="{BASE3-46}" font-size="11.5" text-anchor="middle" fill="{REJ}">2.5%</text>')
    C(f'<line x1="{X3(t):.1f}" y1="{BASE3-38}" x2="{X3(t*0.76):.1f}" y2="{BASE3-5}" stroke="{REJ}" stroke-width="1.2" stroke-opacity="0.8"/>')
C(f'<text x="{X3(-TC):.1f}" y="{TOP3-38}" font-size="11.5" font-weight="bold" text-anchor="middle" fill="{CRIT}">臨界値</text>')
C(f'<text x="{X3(TC):.1f}" y="{TOP3-38}" font-size="11.5" font-weight="bold" text-anchor="middle" fill="{CRIT}">臨界値</text>')
# 軸
C(f'<line x1="{L3-6}" y1="{BASE3}" x2="{R3+6}" y2="{BASE3}" stroke="currentColor" stroke-opacity="0.55"/>')
for t in (-4,-3,-2,-1,0,1,2,3,4):
    C(f'<line x1="{X3(t):.1f}" y1="{BASE3}" x2="{X3(t):.1f}" y2="{BASE3+5}" stroke="currentColor" stroke-opacity="0.45"/>')
    C(f'<text x="{X3(t):.1f}" y="{BASE3+19}" font-size="11" text-anchor="middle" fill="currentColor" fill-opacity="0.7">{t}</text>')
# 下：区間推定での呼び方
C(f'<text x="0" y="{BASE3+46}" font-size="12.5" font-weight="bold" fill="currentColor" fill-opacity="0.85">▼ 区間推定での呼び方</text>')
yb = BASE3 + 72
C(f'<line x1="{X3(-TC):.1f}" y1="{yb}" x2="{X3(TC):.1f}" y2="{yb}" stroke="{CI}" stroke-width="7" stroke-opacity="0.45"/>')
for e in (-TC, TC):
    C(f'<line x1="{X3(e):.1f}" y1="{yb-10}" x2="{X3(e):.1f}" y2="{yb+10}" stroke="{CI}" stroke-width="2.6"/>')
C(f'<text x="{X3(0):.1f}" y="{yb-18}" font-size="12.5" font-weight="bold" text-anchor="middle" fill="{CI}">信頼区間（信頼係数 95%）</text>')
C(f'<text x="{X3(-TC):.1f}" y="{yb+26}" font-size="11.5" font-weight="bold" text-anchor="middle" fill="{CRIT}">下方信頼限界</text>')
C(f'<text x="{X3(TC):.1f}" y="{yb+26}" font-size="11.5" font-weight="bold" text-anchor="middle" fill="{CRIT}">上方信頼限界</text>')
C(f'<text x="{(L3+R3)/2:.1f}" y="{H3-14}" font-size="12.5" text-anchor="middle" fill="currentColor" fill-opacity="0.9">'
  f'まん中 <tspan fill="{ACC}" font-weight="bold">95%</tspan> ＋ 両端 <tspan fill="{REJ}" font-weight="bold">5%</tspan> = 100%'
  f'　／　<tspan font-weight="bold">信頼係数 = 1 − 有意水準</tspan></text>')
C('</svg>')
open(os.path.join(OUT,'08_names.svg'), 'w').write("".join(r).replace("*", "&#42;"))
print('out/08_names.svg', len("".join(r)), 'bytes')
