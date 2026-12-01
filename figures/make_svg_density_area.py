# -*- coding: utf-8 -*-
"""「面積が起こりやすさ」を見せる図。統計学Ⅰ第3回・統計学Ⅱ第5回・両方の第8回で使う。

標準正規分布を面積10%ずつの10本の帯に切る。どの帯も確率は同じ10%なのに、
山の高いところでは幅0.25で足り、裾では1.28より外側ぜんぶ使ってようやく10%になる。
＝「山が高い」とは「狭い幅にたくさん確率が詰まっている」ということ。

🔴 SVG に生の * を書くと Markdown が <em> を入れて SVG が切れるので、書き出し時に置換する。
"""
import os
from scipy import stats

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
os.makedirs(OUT, exist_ok=True)
FONT = "system-ui,-apple-system,'Hiragino Sans','Yu Gothic',Meiryo,sans-serif"
ACC  = "var(--ck-acc,#5c6bc0)"
CRIT = "var(--ck-crit,#ef6c00)"
CI   = "var(--ck-ci,#00897b)"

XMIN, XMAX = -3.4, 3.4
W, H = 720, 412
L, R = 62, 668
TOP, BASE = 98, 290
PK = stats.norm.pdf(0)
def X(z): return L + (z - XMIN) / (XMAX - XMIN) * (R - L)
def Y(d): return BASE - d / PK * (BASE - TOP)

cuts = [XMIN] + [stats.norm.ppf(k / 10) for k in range(1, 10)] + [XMAX]

def band(a, b, n=90):
    pts = [(X(a + (b - a) * i / n), Y(stats.norm.pdf(a + (b - a) * i / n))) for i in range(n + 1)]
    d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return d + f" L{pts[-1][0]:.1f},{BASE:.1f} L{pts[0][0]:.1f},{BASE:.1f} Z"

s = []
A = s.append
A(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-labelledby="dat dad" '
  f'style="width:100%;height:auto;max-width:{W}px;display:block;margin:0.9em auto" font-family="{FONT}" font-size="13">')
A('<title id="dat">どの帯も同じ10%。山の高いところは幅が狭くてすむ</title>')
A('<desc id="dad">標準正規分布の曲線を、面積が10%ずつになるように10本の帯に切った図。'
  'どの帯も確率は同じ10%だが、幅はまるで違う。まん中の帯は幅およそ0.25しかないのに、'
  '両端の帯は1.28より外側すべてを使ってようやく10%になる。'
  'つまり「山が高い」とは「狭い幅にたくさんの確率が詰まっている」ということで、'
  '起こりやすさを表しているのは曲線の高さそのものではなく、曲線の下の面積である。</desc>')
A(f'<text x="0" y="22" font-size="13.5" font-weight="bold" fill="currentColor">10本の帯は、どれも同じ 10%</text>')
A(f'<text x="0" y="42" font-size="12" fill="currentColor" fill-opacity="0.8">起こりやすさは「高さ」ではなく「面積」。高い山とは、狭い幅に確率が詰まっているということ</text>')
for i in range(10):
    a, b = cuts[i], cuts[i + 1]
    op = 0.34 if i % 2 == 0 else 0.17
    A(f'<path d="{band(a,b)}" fill="{ACC}" fill-opacity="{op}" stroke="none"/>')
    A(f'<line x1="{X(b):.1f}" y1="{BASE}" x2="{X(b):.1f}" y2="{Y(stats.norm.pdf(b)):.1f}" '
      f'stroke="{ACC}" stroke-width="1" stroke-opacity="0.55"/>' if i < 9 else '')
    A(f'<text x="{X((a+b)/2):.1f}" y="{BASE-8}" font-size="10.5" text-anchor="middle" fill="{ACC}" fill-opacity="0.95">10%</text>')
pts = [(X(XMIN + (XMAX - XMIN) * i / 400), Y(stats.norm.pdf(XMIN + (XMAX - XMIN) * i / 400))) for i in range(401)]
A('<path d="M' + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts) + f'" fill="none" stroke="{ACC}" stroke-width="2"/>')
A(f'<line x1="{L-6}" y1="{BASE}" x2="{R+6}" y2="{BASE}" stroke="currentColor" stroke-opacity="0.55"/>')
for z in (-3, -2, -1, 0, 1, 2, 3):
    A(f'<line x1="{X(z):.1f}" y1="{BASE}" x2="{X(z):.1f}" y2="{BASE+5}" stroke="currentColor" stroke-opacity="0.45"/>')
    A(f'<text x="{X(z):.1f}" y="{BASE+19}" font-size="11" text-anchor="middle" fill="currentColor" fill-opacity="0.7">{z}</text>')
A(f'<text x="{R+6}" y="{BASE+37}" font-size="11.5" text-anchor="end" fill="currentColor" fill-opacity="0.7">標準偏差いくつ分か（z）</text>')
# まん中の帯の幅
c0, c1 = cuts[4], cuts[6]
A(f'<line x1="{X(c0):.1f}" y1="{TOP-16}" x2="{X(c1):.1f}" y2="{TOP-16}" stroke="{CRIT}" stroke-width="1.6"/>')
for e, d in ((c0, 1), (c1, -1)):
    A(f'<path d="M{X(e):.1f},{TOP-16} l{5*d:.1f},-4 l0,8 Z" fill="{CRIT}"/>')
A(f'<text x="{X(0):.1f}" y="{TOP-24}" font-size="11.5" font-weight="bold" text-anchor="middle" fill="{CRIT}">幅 0.51 で 20%</text>')
# 裾の帯
A(f'<line x1="{X(cuts[9]):.1f}" y1="{BASE+52}" x2="{X(XMAX):.1f}" y2="{BASE+52}" stroke="{CI}" stroke-width="1.6"/>')
A(f'<path d="M{X(XMAX):.1f},{BASE+52} l-5,-4 l0,8 Z" fill="{CI}"/>')
A(f'<text x="{X(2.3):.1f}" y="{BASE+68}" font-size="11.5" font-weight="bold" text-anchor="middle" fill="{CI}">1.28 より外側ぜんぶで、やっと 10%</text>')
A(f'<text x="{(L+R)/2:.1f}" y="{H-14}" font-size="12.5" text-anchor="middle" fill="currentColor" fill-opacity="0.9">'
  f'だから「裾はめったに起きない」。<tspan font-weight="bold">高さが低いからではなく、面積が小さいから</tspan>である</text>')
A('</svg>')
open(os.path.join(OUT, "density_area.svg"), "w").write("".join(s).replace("*", "&#42;"))
print("out/density_area.svg", len("".join(s)), "bytes")
print("まん中の帯(40-60%)の幅:", round(cuts[6] - cuts[4], 4), " 裾の境目:", round(cuts[9], 4))
