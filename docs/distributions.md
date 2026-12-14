# 資料　3つの分布の式 ―― 正規分布・t分布・F分布

**この授業で使う分布は3つだけである。**第6回から第9回まで、この3つが順に出てくる。

ところが授業では「形」と「使い方」ばかり見てきて、**式そのもの**は並べていなかった。
ここにまとめて置く。**式を暗記する必要はない。**ただ、

- 3つとも**たった1〜2個の数（自由度）だけで形が決まる**こと
- その数を大きくすると、**t分布が正規分布に近づく**こと
- **t分布とF分布は、同じものを2通りに書いたもの**であること

――この3つは、式を見たほうが早い。下に**自由度を動かして確かめられる道具**を置いた。

!!! tip "どこで使ったか"
    - **正規分布** … [第6回 標本とCLT](06_sampling_clt.md)、[第7回 推定と信頼区間](07_estimation.md)
    - **t分布** … [第7回](07_estimation.md)、[第8回 仮説検定とt検定](08_ttest.md)
    - **F分布** … [第9回 分散分析ANOVA](09_anova.md)

---

## 1. 正規分布 \( N(\mu,\sigma^2) \)

$$ f(x)\;=\;\frac{1}{\sqrt{2\pi}\,\sigma}\exp\!\left(-\frac{(x-\mu)^2}{2\sigma^2}\right) \qquad (-\infty<x<\infty) $$

| 記号 | 意味 |
|---|---|
| \( \mu \) | 中心（平均）。**左右にずらすだけ**で、形は変えない |
| \( \sigma \) | ばらつき（標準偏差）。**横に伸び縮みさせる**。縦は、面積が1に保たれるよう自動で決まる |
| \( \frac{1}{\sqrt{2\pi}\,\sigma} \) | 面積を1にするための**つじつま合わせの係数**。山の高さそのもの |

\( \mu=0,\sigma=1 \) のときを**標準正規分布** \( N(0,1) \) と呼び、変数を \( z \) と書く。

$$ f(z)\;=\;\frac{1}{\sqrt{2\pi}}\,e^{-z^2/2} $$

!!! note "指数の中が \( -z^2/2 \) であることの意味"
    中心から離れるほど、**距離の2乗で**密度が落ちる。だから裾は**猛烈に速く**薄くなる。
    \( z=3 \) の密度は \( z=0 \) の \( e^{-4.5}\approx 1/90 \) である。
    「正規分布では3σの外はめったに出ない」というのは、この形から来ている。

---

## 2. t分布（自由度 \( \nu \)）

$$ f(t)\;=\;\frac{\Gamma\!\left(\dfrac{\nu+1}{2}\right)}{\sqrt{\pi\nu}\;\Gamma\!\left(\dfrac{\nu}{2}\right)}\left(1+\frac{t^2}{\nu}\right)^{-\frac{\nu+1}{2}} \qquad (-\infty<t<\infty) $$

| 記号 | 意味 |
|---|---|
| \( \nu \) | **自由度**。1標本の検定なら \( n-1 \)、2群の比較なら2つの群の情報から決まる |
| \( \Gamma(a) \) | **ガンマ関数** \( \Gamma(a)=\int_0^\infty u^{a-1}e^{-u}\,du \)。階乗を小数にまで伸ばしたもので、整数なら \( \Gamma(k)=(k-1)! \) |
| 前の分数 | ここも**面積を1にするための係数**。\( t \) を含まないので、形には関わらない |

**形を決めているのは \( \left(1+t^2/\nu\right)^{-\frac{\nu+1}{2}} \) だけ**である。

!!! warning "正規分布との決定的な違いは、裾の落ち方"
    | | 裾の落ち方 |
    |---|---|
    | 正規分布 | \( e^{-z^2/2} \) ―― **指数で**落ちる（猛烈に速い） |
    | t分布 | \( \lvert t\rvert^{-(\nu+1)} \) ―― **べき乗でしか**落ちない（ゆっくり） |

    だから t分布のほうが**裾が厚い**。母分散が分からず \( s \) で代用したぶんの不確かさが、
    この厚みになっている。**臨界値が 1.96 より大きくなる**のはこのためである。

!!! success "\( \nu \) を大きくすると正規分布になる"
    \( \left(1+\dfrac{t^2}{\nu}\right)^{-\frac{\nu+1}{2}} \;\xrightarrow[\nu\to\infty]{}\; e^{-t^2/2} \)

    \( \left(1+\dfrac{a}{\nu}\right)^{\nu}\to e^{a} \) という、あの極限そのものである。
    **下の道具で \( \nu \) を動かすと、この収束が目で見える。**

t分布の式がどこから来るのか（\( Z/\sqrt{V/\nu} \) の形から積分で導く）は、
統計学Ⅱの[第7回「t分布の密度関数はどこから来るのか」](https://aonoa68.github.io/toukei-2/07_interval/#t-density)に全文ある。

---

## 3. F分布（自由度 \( d_1, d_2 \)）

$$ f(x)\;=\;\frac{\Gamma\!\left(\dfrac{d_1+d_2}{2}\right)}{\Gamma\!\left(\dfrac{d_1}{2}\right)\Gamma\!\left(\dfrac{d_2}{2}\right)}\left(\frac{d_1}{d_2}\right)^{\frac{d_1}{2}}\; \frac{x^{\frac{d_1}{2}-1}}{\left(1+\dfrac{d_1}{d_2}x\right)^{\frac{d_1+d_2}{2}}} \qquad (x>0) $$

| 記号 | 意味 |
|---|---|
| \( d_1 \) | **分子**の自由度。ANOVAでは \( k-1 \)（群の数 − 1） |
| \( d_2 \) | **分母**の自由度。ANOVAでは \( N-k \)（全体の人数 − 群の数） |
| \( x>0 \) | F は**ばらつきの比**なので、**負にならない**。左右対称でもない |

F は2つのばらつきの比だから、**「差がない」とき 1 のあたり**に集まる。
ただし比は小さいほうに偏るので、**半分以上は1より小さい**（[第9回](09_anova.md)で確かめたとおり）。

!!! note "分母の自由度を大きくすると"
    \( d_2\to\infty \) で、分母のばらつきが「真の値」に固まる。すると
    \( F \) は \( \chi^2(d_1)/d_1 \) に近づく ―― つまり**分子だけの分布**になる。
    下の道具②で \( d_2 \) を右に振ると、形が動かなくなるのが見える。

---

## 4. 3つはどうつながっているか

| 関係 | 式 | 言葉で言うと |
|---|---|---|
| t → 正規 | \( t(\nu) \xrightarrow{\nu\to\infty} N(0,1) \) | 標本が増えれば、\( s \) で代用した不確かさが消える |
| **t² = F** | \( t(\nu)^2 \;=\; F(1,\nu) \) | **2群の比較は、ANOVAの特別な場合**。第8回と第9回は別の道具ではない |
| F → χ² | \( F(d_1,d_2) \xrightarrow{d_2\to\infty} \chi^2(d_1)/d_1 \) | 分母が確かなら、分子のばらつきだけが残る |

🔴 **2番目が、第8回と第9回をつなぐ。**
2群だけのANOVAは \( k=2 \) なので \( d_1=k-1=1 \)。このとき F は t の2乗にぴったり等しく、
**p値も完全に一致する。**ANOVAは「t検定を3群以上に伸ばしたもの」というより、
**t検定のほうがANOVAの一番小さい場合**である。下の道具③で、数値が一致することを確かめられる。

---

## 5. 動かして確かめる

!!! info "ここから下は、動かす道具です"
    すべてこのページの中で計算している。表示される数値は**その場で計算した本物**で、
    書き込んだ値ではない。スライダーを動かすと、数値も図も同時に変わる。

<style>
.dz{border:1px solid var(--md-default-fg-color--lightest);border-radius:.3rem;padding:.9rem 1rem;margin:1.1rem 0}
.dz h4{margin:.1rem 0 .7rem;font-size:.95rem}
.dz-row{display:flex;flex-wrap:wrap;gap:.6rem 1.2rem;align-items:center;margin:.35rem 0}
.dz-row label{font-size:.8rem;min-width:9.5em}
.dz-row input[type=range]{flex:1 1 150px;min-width:130px}
.dz-val{font-variant-numeric:tabular-nums;font-weight:700;min-width:4.2em;display:inline-block}
.dz canvas{width:100%;height:auto;display:block;margin:.6rem 0 .2rem}
.dz-out{font-size:.82rem;line-height:1.75}
.dz-out table{font-size:.82rem;margin:.4rem 0}
.dz-out td,.dz-out th{padding:.2em .6em}
.dz-num{font-variant-numeric:tabular-nums;font-weight:700}
.dz-legend{font-size:.78rem;display:flex;gap:1.1rem;flex-wrap:wrap;margin:.1rem 0 .3rem}
.dz-legend span{display:inline-flex;align-items:center;gap:.35em}
.dz-swatch{width:1.5em;height:0;border-top-width:3px;display:inline-block}
</style>

<div class="dz" id="dz1">
<h4>道具① t分布は、自由度を上げると正規分布になる</h4>
<div class="dz-legend">
  <span><i class="dz-swatch" style="border-top:3px solid var(--ck-rej)"></i>t分布 (ν)</span>
  <span><i class="dz-swatch" style="border-top:3px dashed var(--ck-acc)"></i>標準正規分布 N(0,1)</span>
</div>
<div class="dz-row"><label>自由度 ν</label><input type="range" id="d1-nu" min="1" max="200" value="3" step="1"><span class="dz-val" id="d1-nuv">3</span></div>
<canvas id="d1-c" width="760" height="300"></canvas>
<div class="dz-out" id="d1-out"></div>
</div>

<div class="dz" id="dz2">
<h4>道具② F分布の形は、2つの自由度で決まる</h4>
<div class="dz-legend">
  <span><i class="dz-swatch" style="border-top:3px solid var(--ck-ci)"></i>F分布 (d₁, d₂)</span>
  <span><i class="dz-swatch" style="border-top:3px dashed var(--ck-crit)"></i>χ²(d₁)/d₁（d₂→∞ の行き先）</span>
</div>
<div class="dz-row"><label>分子の自由度 d₁</label><input type="range" id="d2-a" min="1" max="30" value="2" step="1"><span class="dz-val" id="d2-av">2</span></div>
<div class="dz-row"><label>分母の自由度 d₂</label><input type="range" id="d2-b" min="2" max="300" value="10" step="1"><span class="dz-val" id="d2-bv">10</span></div>
<canvas id="d2-c" width="760" height="300"></canvas>
<div class="dz-out" id="d2-out"></div>
</div>

<div class="dz" id="dz3">
<h4>道具③ t(ν)² と F(1, ν) は同じもの</h4>
<p style="font-size:.84rem;margin:.2rem 0 .5rem">両側5%のt検定の臨界値 t* を2乗した値と、F(1, ν) の上側5%点を、同じ ν で並べる。</p>
<div class="dz-row"><label>自由度 ν</label><input type="range" id="d3-nu" min="1" max="200" value="10" step="1"><span class="dz-val" id="d3-nuv">10</span></div>
<div class="dz-out" id="d3-out"></div>
</div>

<script>
(function(){
  "use strict";
  // ---- ガンマ関数の対数（Lanczos近似）----
  var LG=[676.5203681218851,-1259.1392167224028,771.32342877765313,-176.61502916214059,
          12.507343278686905,-0.13857109526572012,9.9843695780195716e-6,1.5056327351493116e-7];
  function lgamma(z){
    if(z<0.5) return Math.log(Math.PI/Math.sin(Math.PI*z))-lgamma(1-z);
    z-=1; var x=0.99999999999980993;
    for(var i=0;i<8;i++) x+=LG[i]/(z+i+1);
    var t=z+7.5;
    return 0.5*Math.log(2*Math.PI)+(z+0.5)*Math.log(t)-t+Math.log(x);
  }
  // ---- 正則化不完全ベータ関数（連分数・Lentz法）----
  function betacf(a,b,x){
    var MAXIT=200, EPS=3e-14, FPMIN=1e-300;
    var qab=a+b, qap=a+1, qam=a-1, c=1, d=1-qab*x/qap;
    if(Math.abs(d)<FPMIN) d=FPMIN;
    d=1/d; var h=d;
    for(var m=1;m<=MAXIT;m++){
      var m2=2*m, aa=m*(b-m)*x/((qam+m2)*(a+m2));
      d=1+aa*d; if(Math.abs(d)<FPMIN) d=FPMIN;
      c=1+aa/c; if(Math.abs(c)<FPMIN) c=FPMIN;
      d=1/d; h*=d*c;
      aa=-(a+m)*(qab+m)*x/((a+m2)*(qap+m2));
      d=1+aa*d; if(Math.abs(d)<FPMIN) d=FPMIN;
      c=1+aa/c; if(Math.abs(c)<FPMIN) c=FPMIN;
      d=1/d; var del=d*c; h*=del;
      if(Math.abs(del-1)<EPS) break;
    }
    return h;
  }
  function ibeta(a,b,x){
    if(x<=0) return 0; if(x>=1) return 1;
    var bt=Math.exp(lgamma(a+b)-lgamma(a)-lgamma(b)+a*Math.log(x)+b*Math.log(1-x));
    if(x < (a+1)/(a+b+2)) return bt*betacf(a,b,x)/a;
    return 1-bt*betacf(b,a,1-x)/b;
  }
  // ---- 密度 ----
  function normPdf(z){ return Math.exp(-z*z/2)/Math.sqrt(2*Math.PI); }
  function tPdf(t,v){
    return Math.exp(lgamma((v+1)/2)-lgamma(v/2)-0.5*Math.log(Math.PI*v)
                    -((v+1)/2)*Math.log1p(t*t/v));
  }
  function fPdf(x,d1,d2){
    if(x<=0) return 0;
    return Math.exp(lgamma((d1+d2)/2)-lgamma(d1/2)-lgamma(d2/2)
                    +(d1/2)*Math.log(d1/d2)+(d1/2-1)*Math.log(x)
                    -((d1+d2)/2)*Math.log1p(d1*x/d2));
  }
  function chi2sPdf(x,d1){            // χ²(d1)/d1 の密度
    if(x<=0) return 0; var y=d1*x;
    return Math.exp((d1/2-1)*Math.log(y)-y/2-(d1/2)*Math.LN2-lgamma(d1/2)+Math.log(d1));
  }
  // ---- 分布関数と分位点 ----
  function tCdf(t,v){
    var p=0.5*ibeta(v/2,0.5,v/(v+t*t));
    return t>0 ? 1-p : p;
  }
  function fCdf(x,d1,d2){
    if(x<=0) return 0;
    return ibeta(d1/2,d2/2,d1*x/(d1*x+d2));
  }
  function bisect(cdf,p,lo,hi){
    for(var i=0;i<200;i++){ var m=(lo+hi)/2; if(cdf(m)<p) lo=m; else hi=m; }
    return (lo+hi)/2;
  }
  function tCrit(v){ return bisect(function(x){return tCdf(x,v);},0.975,0,1e4); }
  function fCrit(d1,d2){ return bisect(function(x){return fCdf(x,d1,d2);},0.95,0,1e7); }

  // ---- 描画 ----
  function css(name,fb){
    var v=getComputedStyle(document.documentElement).getPropertyValue(name).trim();
    return v||fb;
  }
  function plot(cv,xs,series,opt){
    var dpr=window.devicePixelRatio||1;
    var w=cv.clientWidth||760, h=opt.h||300;
    cv.width=Math.round(w*dpr); cv.height=Math.round(h*dpr);
    cv.style.height=h+"px";
    var g=cv.getContext("2d"); g.setTransform(dpr,0,0,dpr,0,0);
    g.clearRect(0,0,w,h);
    var fg=css("--md-default-fg-color","#000"), faint=css("--md-default-fg-color--lightest","#ddd");
    var L=46,R=12,T=12,B=30, pw=w-L-R, ph=h-T-B;
    var ymax=0;
    series.forEach(function(s){ s.ys.forEach(function(y){ if(isFinite(y)&&y>ymax) ymax=y; }); });
    ymax=ymax*1.12||1;
    var x0=xs[0], x1=xs[xs.length-1];
    var X=function(x){ return L+(x-x0)/(x1-x0)*pw; };
    var Y=function(y){ return T+ph-(y/ymax)*ph; };
    // 枠と目盛
    g.strokeStyle=faint; g.lineWidth=1; g.font="11px system-ui,sans-serif";
    g.fillStyle=fg; g.globalAlpha=0.75;
    var ticks=opt.ticks;
    ticks.forEach(function(tx){
      g.globalAlpha=0.18; g.beginPath(); g.moveTo(X(tx),T); g.lineTo(X(tx),T+ph); g.stroke();
      g.globalAlpha=0.75; g.textAlign="center"; g.fillText(String(tx),X(tx),T+ph+16);
    });
    for(var k=0;k<=4;k++){
      var yv=ymax*k/4;
      g.globalAlpha=0.18; g.beginPath(); g.moveTo(L,Y(yv)); g.lineTo(L+pw,Y(yv)); g.stroke();
      g.globalAlpha=0.75; g.textAlign="right"; g.fillText(yv.toFixed(2),L-6,Y(yv)+3.5);
    }
    g.globalAlpha=1;
    g.textAlign="center"; g.fillText(opt.xlabel,L+pw/2,h-3);
    // 曲線
    series.forEach(function(s){
      g.strokeStyle=s.color; g.lineWidth=s.w||2.4;
      g.setLineDash(s.dash?[7,5]:[]);
      g.beginPath(); var started=false;
      for(var i=0;i<xs.length;i++){
        var y=s.ys[i];
        if(!isFinite(y)||y>ymax*3){ started=false; continue; }
        var px=X(xs[i]), py=Y(Math.min(y,ymax));
        if(!started){ g.moveTo(px,py); started=true; } else g.lineTo(px,py);
      }
      g.stroke(); g.setLineDash([]);
    });
  }
  function lin(a,b,n){ var o=[],i; for(i=0;i<=n;i++) o.push(a+(b-a)*i/n); return o; }
  function fmt(x,d){ return x.toFixed(d===undefined?3:d); }

  // ---- 道具① ----
  var g1={nu:document.getElementById("d1-nu"),nuv:document.getElementById("d1-nuv"),
          c:document.getElementById("d1-c"),out:document.getElementById("d1-out")};
  var Z975=1.959963985;
  function draw1(){
    var v=+g1.nu.value; g1.nuv.textContent=v;
    var xs=lin(-5,5,500);
    plot(g1.c,xs,[
      {ys:xs.map(function(x){return normPdf(x);}),color:css("--ck-acc","#5c6bc0"),dash:true,w:2},
      {ys:xs.map(function(x){return tPdf(x,v);}),color:css("--ck-rej","#c62828")}
    ],{xlabel:"t",ticks:[-4,-3,-2,-1,0,1,2,3,4]});
    var tc=tCrit(v);
    g1.out.innerHTML=
      '<table><tr><th></th><th>t分布 (ν='+v+')</th><th>正規分布</th><th>差</th></tr>'+
      '<tr><td>中央の高さ f(0)</td><td class="dz-num">'+fmt(tPdf(0,v))+'</td><td class="dz-num">'+fmt(normPdf(0))+'</td><td class="dz-num">'+fmt(tPdf(0,v)-normPdf(0))+'</td></tr>'+
      '<tr><td>裾の高さ f(3)</td><td class="dz-num">'+fmt(tPdf(3,v),5)+'</td><td class="dz-num">'+fmt(normPdf(3),5)+'</td><td class="dz-num">'+fmt(tPdf(3,v)-normPdf(3),5)+'</td></tr>'+
      '<tr><td><b>両側5%の臨界値</b></td><td class="dz-num">'+fmt(tc)+'</td><td class="dz-num">'+fmt(Z975)+'</td><td class="dz-num">'+fmt(tc-Z975)+'</td></tr>'+
      '</table>'+
      '<p>ν を右へ動かすと、3行とも差がゼロに近づく。とくに臨界値が <b>'+fmt(tc)+'</b> から 1.960 に寄っていく。'+
      (v<=2?' <b>ν が小さいうちは裾が極端に厚い。</b>（ν=1 では平均すら定まらない）':'')+'</p>';
  }
  // ---- 道具② ----
  var g2={a:document.getElementById("d2-a"),av:document.getElementById("d2-av"),
          b:document.getElementById("d2-b"),bv:document.getElementById("d2-bv"),
          c:document.getElementById("d2-c"),out:document.getElementById("d2-out")};
  function draw2(){
    var d1=+g2.a.value, d2=+g2.b.value;
    g2.av.textContent=d1; g2.bv.textContent=d2;
    var xs=lin(0.001,4,500);
    plot(g2.c,xs,[
      {ys:xs.map(function(x){return chi2sPdf(x,d1);}),color:css("--ck-crit","#ef6c00"),dash:true,w:2},
      {ys:xs.map(function(x){return fPdf(x,d1,d2);}),color:css("--ck-ci","#00897b")}
    ],{xlabel:"F",ticks:[0,1,2,3,4]});
    var mean=d2>2?d2/(d2-2):NaN;
    var below1=fCdf(1,d1,d2);
    var fc=fCrit(d1,d2);
    g2.out.innerHTML=
      '<table>'+
      '<tr><td>平均（d₂&gt;2 のとき d₂/(d₂−2)）</td><td class="dz-num">'+(d2>2?fmt(mean):"定まらない")+'</td></tr>'+
      '<tr><td><b>F が 1 より小さくなる確率</b></td><td class="dz-num">'+fmt(below1*100,1)+'%</td></tr>'+
      '<tr><td>上側5%点（これを超えたら有意）</td><td class="dz-num">'+fmt(fc)+'</td></tr>'+
      '</table>'+
      '<p>「差がない」ときでも <b>'+fmt(below1*100,1)+'%</b> は1より小さい側に出る。'+
      'd₂ を右へ動かすと、実線が破線（χ²(d₁)/d₁）に重なっていく。</p>';
  }
  // ---- 道具③ ----
  var g3={nu:document.getElementById("d3-nu"),nuv:document.getElementById("d3-nuv"),
          out:document.getElementById("d3-out")};
  function draw3(){
    var v=+g3.nu.value; g3.nuv.textContent=v;
    var tc=tCrit(v), fc=fCrit(1,v);
    var xs=[0.5,1.5,3,6];
    var rows=xs.map(function(x){
      return '<tr><td>x = '+x+'</td><td class="dz-num">'+fPdf(x,1,v).toFixed(6)+
             '</td><td class="dz-num">'+(tPdf(Math.sqrt(x),v)/Math.sqrt(x)).toFixed(6)+'</td></tr>';
    }).join("");
    g3.out.innerHTML=
      '<table><tr><th>ν = '+v+'</th><th>値</th></tr>'+
      '<tr><td>t検定の臨界値 t*（両側5%）</td><td class="dz-num">'+fmt(tc,4)+'</td></tr>'+
      '<tr><td>それを2乗した値 (t*)²</td><td class="dz-num">'+fmt(tc*tc,4)+'</td></tr>'+
      '<tr><td>F(1, ν) の上側5%点</td><td class="dz-num">'+fmt(fc,4)+'</td></tr>'+
      '<tr><td><b>差</b></td><td class="dz-num">'+(tc*tc-fc).toExponential(2)+'</td></tr>'+
      '</table>'+
      '<p>ν をどこに動かしても、<b>(t*)² と F の上側5%点は一致する。</b>'+
      '偶然ではなく、密度そのものが一致しているからである。'+
      ' ƒ<sub>F</sub>(x; 1, ν) と ƒ<sub>t</sub>(√x; ν)/√x を並べる：</p>'+
      '<table><tr><th>x</th><th>F(1,ν) の密度</th><th>t(ν)² の密度</th></tr>'+rows+'</table>';
  }

  function drawAll(){ draw1(); draw2(); draw3(); }
  [g1.nu,g2.a,g2.b,g3.nu].forEach(function(el){
    el.addEventListener("input",function(){
      if(el===g1.nu) draw1(); else if(el===g3.nu) draw3(); else draw2();
    });
  });
  var rt; window.addEventListener("resize",function(){ clearTimeout(rt); rt=setTimeout(drawAll,150); });
  new MutationObserver(drawAll).observe(document.body,{attributes:true,attributeFilter:["data-md-color-scheme"]});
  drawAll();
})();
</script>

---

## 6. 式を覚えなくてよい理由

試験はない。課題でこの式を書かせることもしない。

**覚えてほしいのは、式そのものではなく、この3つである。**

1. **自由度という数が、形のすべてを決めている。**だから「自由度いくつの表を見るか」が大事になる。
2. **t分布の裾が厚いのは、母分散を推定で代用したから。**自由度が上がれば、その借りは返される。
3. **t検定とANOVAは別の道具ではない。**\( t^2=F \) で、同じ不等式の別の書き方である。

[第8回](08_ttest.md)で見た「区間推定と検定は同じ1本の不等式」も、
ここで言う「t²=F」も、**同じことを言っている** ―― 道具が増えたのではなく、
**1つのものを別の角度から見ているだけ**である。
