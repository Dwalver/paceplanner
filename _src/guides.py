"""Guide pages for PacePlanner. Each weekly run may append ONE new dict to GUIDES.
Keys: slug, title (<60ch ideally), desc, h1, lead, body (HTML cards; links relative to guides/<slug>/), faq [(q,a)]."""
MI = 1.609344
ETSY_BUNDLE = "https://www.etsy.com/listing/4621577122"

def _fmt(sec):
    sec = int(round(sec)); h, r = divmod(sec, 3600); m, s = divmod(r, 60)
    return f"{h}:{m:02d}:{s:02d}" if h else f"{m}:{s:02d}"

def _riegel(t, d1, d2, k=1.06):
    return t * (d2 / d1) ** k

_rows = "".join(
    f"<tr><td><b>{_fmt(t)}</b></td><td>{_fmt(_riegel(t,5,10))}</td><td>{_fmt(_riegel(t,5,21.0975))}</td>"
    f"<td>{_fmt(_riegel(t,5,42.195))}</td><td>{_fmt(_riegel(t,5,42.195)/42.195)}</td></tr>"
    for t in range(17*60, 40*60+1, 60))

_calc = """<section class="card">
<h2>Race time predictor</h2>
<p>Enter a recent race result and the distance you want to predict.</p>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:10px;align-items:end">
<label>Your race<br><select id="d1" style="width:100%;padding:8px"><option value="5">5K</option><option value="10">10K</option><option value="21.0975">Half marathon</option><option value="42.195">Marathon</option></select></label>
<label>Your time (h:mm:ss or mm:ss)<br><input id="t1" value="25:00" style="width:100%;padding:8px"></label>
<label>Predict<br><select id="d2" style="width:100%;padding:8px"><option value="5">5K</option><option value="10">10K</option><option value="21.0975" selected>Half marathon</option><option value="42.195">Marathon</option></select></label>
</div>
<p id="out" style="font-size:1.15rem;margin-top:14px"></p>
<script>
(function(){
 const $=id=>document.getElementById(id);
 const parse=s=>{const p=s.trim().split(':').map(Number);if(p.some(isNaN))return NaN;return p.reduce((a,b)=>a*60+b,0)};
 const fmt=x=>{x=Math.round(x);const h=Math.floor(x/3600),m=Math.floor(x%3600/60),s=x%60;return (h?h+':'+String(m).padStart(2,'0'):m)+':'+String(s).padStart(2,'0')};
 function go(){const t=parse($('t1').value),d1=+$('d1').value,d2=+$('d2').value;
  if(!(t>0)){$('out').textContent='Enter a time like 25:00 or 1:52:30.';return}
  const p=t*Math.pow(d2/d1,1.06);
  $('out').innerHTML='Predicted time: <b>'+fmt(p)+'</b> &middot; pace '+fmt(p/d2)+' /km &middot; '+fmt(p/d2*1.609344)+' /mile';}
 ['d1','t1','d2'].forEach(i=>$(i).addEventListener('input',go));go();
})();
</script>
</section>"""

GUIDES = [
 dict(
  slug="race-time-predictor",
  title="Race Time Predictor: 5K to 10K, Half & Marathon Times | PacePlanner",
  desc="Predict your 10K, half marathon and marathon time from a 5K or 10K result, with a free calculator and a 5K conversion chart.",
  h1="Race time predictor: convert your 5K time to 10K, half and marathon",
  lead="Use one recent race to estimate what you can run at any other distance, and how much to trust the number.",
  body=_calc + f"""
<section class="card">
<h2>5K to 10K, half marathon and marathon conversion chart</h2>
<p>Predicted equivalent times for every 5K result from 17:00 to 40:00, using Riegel's formula (T2 = T1 × (D2 / D1)<sup>1.06</sup>). The last column is the marathon pace per kilometre.</p>
<div class="tbl"><table><thead><tr><th>5K time</th><th>10K</th><th>Half marathon</th><th>Marathon</th><th>Marathon /km</th></tr></thead><tbody>{_rows}</tbody></table></div>
</section>
<section class="card">
<h2>How accurate are race time predictions?</h2>
<p>Riegel's formula works well between 5K and half marathon if you have trained for the longer distance. For the marathon it is usually optimistic: most recreational runners finish 5 to 10 percent slower than the prediction unless they have run 50+ km a week and long runs of 30 km or more.</p>
<ul>
<li><b>Use a recent result.</b> A race from the last 6 to 8 weeks, run flat out on a flat course.</li>
<li><b>Predict from the closest distance.</b> A half marathon predicts a marathon far better than a 5K does.</li>
<li><b>Treat the marathon number as a ceiling.</b> Start at the predicted pace plus 5 to 10 seconds per km and speed up after 30 km if you feel good.</li>
</ul>
</section>
<section class="card cta">
<h2>Got your goal time? Train for it</h2>
<p>The free PacePlanner generator turns your race date and predicted time into a week-by-week plan with the target pace for every run. Prefer a spreadsheet? The Etsy plans fill in dates and paces automatically.</p>
<a class="btn" href="../../plan/">Build my free plan</a><a class="btn alt" href="{ETSY_BUNDLE}" rel="noopener">Spreadsheet plans (5K to marathon)</a>
<p style="margin-top:12px">Need the pace per km or mile for a time? See the <a href="../../pace-chart/">pace charts</a> or the <a href="../../">pace calculator</a>.</p>
</section>""",
  faq=[("What marathon time does a 25 minute 5K predict?", f"Riegel's formula predicts about {_fmt(_riegel(1500,5,42.195))} for the marathon and {_fmt(_riegel(1500,5,21.0975))} for the half. Most runners without high mileage should expect a marathon 5 to 10 percent slower."),
       ("What half marathon time does a 50 minute 10K predict?", f"About {_fmt(_riegel(3000,10,21.0975))}, which is {_fmt(_riegel(3000,10,21.0975)/21.0975)} per kilometre."),
       ("What is Riegel's formula?", "It is a race time prediction published by Peter Riegel in 1977: T2 = T1 × (D2 / D1)^1.06. The exponent 1.06 reflects how much a runner slows down as the distance increases."),
       ("Can I run a sub-4 marathon?", f"A 4:00:00 marathon roughly matches a {_fmt(14400/(42.195/5)**1.06)} 5K or a {_fmt(14400/(42.195/21.0975)**1.06)} half marathon by Riegel's formula, but you also need the endurance from several months of consistent training.")]),
]

_Z = [("Easy",1.25,1.38),("Long run",1.22,1.32),("Tempo",1.06,1.09),("Interval",0.98,1.02),("Speed reps",0.93,0.97)]
def _ztable(mult, unit):
    head = "<tr><th>5K time</th>" + "".join(f"<th>{n} /{unit}</th>" for n,_,_ in _Z) + f"<th>Marathon pace /{unit}</th></tr>"
    rows = ""
    for t in range(18*60, 40*60+1, 60):
        p = t/5*mult
        rows += f"<tr><td><b>{_fmt(t)}</b></td>" + "".join(f"<td>{_fmt(p*a)}–{_fmt(p*b)}</td>" for _,a,b in _Z) + f"<td>{_fmt(_riegel(t,5,42.195)/42.195*mult)}</td></tr>"
    return f'<div class="tbl"><table><thead>{head}</thead><tbody>{rows}</tbody></table></div>'

GUIDES.append(dict(
  slug="training-paces",
  title="Training Pace Chart: Easy, Tempo & Interval Paces by 5K Time | PacePlanner",
  desc="Training pace chart with easy, long run, tempo, interval and speed paces per km and per mile for every 5K time from 18 to 40 minutes.",
  h1="Training pace chart: easy, tempo and interval paces by 5K time",
  lead="Find the right pace for every type of run from one recent 5K result, per km and per mile.",
  body=f"""<section class="card">
<h2>How to use this chart</h2>
<p>Find your most recent 5K time (a race or an all-out time trial from the last 6 to 8 weeks) and read across. Run most of your week at the <b>easy</b> pace, and keep the hard paces for one or two sessions a week. Have a 10K or half marathon result instead? Convert it with the <a href="../race-time-predictor/">race time predictor</a> first, or use the <a href="../../#zones">training pace calculator</a>.</p>
</section>
<section class="card">
<h2>Training paces per kilometre</h2>
{_ztable(1,"km")}
</section>
<section class="card">
<h2>Training paces per mile</h2>
{_ztable(MI,"mi")}
</section>
<section class="card">
<h2>What each pace is for</h2>
<ul>
<li><b>Easy:</b> 70 to 80 percent of your weekly running. Conversational, builds aerobic base and lets you recover.</li>
<li><b>Long run:</b> your weekly longest run, steady and controlled. Builds endurance for 10K and up.</li>
<li><b>Tempo (threshold):</b> comfortably hard, roughly the pace you could race for an hour. Typical session: 20 to 30 minutes continuous, or 3 × 10 minutes with short jogs.</li>
<li><b>Interval:</b> close to 5K race pace. Typical session: 5 × 1 km or 6 × 800 m with 2 to 3 minutes easy jogging between.</li>
<li><b>Speed reps:</b> short and fast, 200 to 400 m with full recovery. Improves form and running economy.</li>
</ul>
<p>The most common mistake is running easy days too fast. If your easy pace feels slow, it is probably right.</p>
</section>
<section class="card cta">
<h2>Get these paces in a week-by-week plan</h2>
<p>The free PacePlanner generator builds a full plan from your race date and goal time, with the target pace for every run. The Etsy spreadsheet plans do the same in Excel or Google Sheets.</p>
<a class="btn" href="../../plan/">Build my free plan</a><a class="btn alt" href="{ETSY_BUNDLE}" rel="noopener">Spreadsheet plans (5K to marathon)</a>
</section>""",
  faq=[("What pace should my easy runs be?", "About 25 to 38 percent slower per km than your current 5K race pace. For a 25:00 5K (5:00/km) that is roughly 6:15 to 6:54 per km."),
       ("What is tempo pace for a 25 minute 5K?", f"About {_fmt(300*1.06)} to {_fmt(300*1.09)} per km, or {_fmt(300*1.06*MI)} to {_fmt(300*1.09*MI)} per mile."),
       ("How often should I run at tempo or interval pace?", "One or two hard sessions a week is enough for most recreational runners. The rest of the week should be easy running."),
       ("Should I train by pace or heart rate?", "Both work. Pace is simpler on flat routes; heart rate is better on hills, in heat, or when you are tired. Use the paces here as a guide and slow down if the effort feels harder than described.")]))

GUIDES.append(dict(
  slug="how-long-to-train",
  title="How Long to Train for a 5K, 10K, Half or Marathon | PacePlanner",
  desc="How many weeks you need to train for a 5K, 10K, half marathon or marathon, by starting fitness, with weekly mileage targets and a free plan generator.",
  h1="How long does it take to train for a 5K, 10K, half marathon or marathon?",
  lead="The short answer: 8 weeks for a 5K, 10 for a 10K, 12 for a half and 16 to 20 for a marathon. Here is how to adjust that for where you are starting from.",
  body=f"""<section class="card">
<h2>Training time by distance and starting point</h2>
<div style="overflow-x:auto"><table>
<thead><tr><th>Distance</th><th>New to running</th><th>Running 2 to 3 times a week</th><th>Already racing</th><th>Peak long run</th></tr></thead>
<tbody>
<tr><td><b>5K</b></td><td>9 weeks (walk/run)</td><td>6 to 8 weeks</td><td>6 weeks</td><td>6 to 8 km</td></tr>
<tr><td><b>10K</b></td><td>12 to 14 weeks</td><td>8 to 10 weeks</td><td>8 weeks</td><td>12 to 14 km</td></tr>
<tr><td><b>Half marathon</b></td><td>16 to 20 weeks</td><td>12 weeks</td><td>10 weeks</td><td>16 to 19 km</td></tr>
<tr><td><b>Marathon</b></td><td>at least 6 months, half first</td><td>18 to 20 weeks</td><td>16 weeks</td><td>30 to 34 km</td></tr>
<tr><td><b>50K ultra</b></td><td>not recommended</td><td>20 to 24 weeks</td><td>16 to 20 weeks</td><td>35 to 42 km</td></tr>
</tbody></table></div>
<p>"New to running" means you cannot yet run 20 to 30 minutes without stopping. If that is you, start with a couch to 5K block before any longer plan.</p>
</section>
<section class="card">
<h2>Why plans have the length they do</h2>
<ul>
<li><b>Base before speed.</b> Your heart and lungs adapt in weeks, but tendons and bones need months. Most injuries come from adding distance faster than about 10 percent a week.</li>
<li><b>Build, peak, taper.</b> A plan builds mileage in blocks of 3 easier-harder weeks, peaks 3 weeks before race day, then tapers so you start fresh: 1 week for a 5K or 10K, 2 for a half, 2 to 3 for a marathon.</li>
<li><b>Room for real life.</b> Good plans assume you will miss a few runs. A 16 week plan has slack that an 8 week crash plan does not.</li>
</ul>
</section>
<section class="card">
<h2>What if my race is sooner?</h2>
<p>Shorten the build phase, never the taper. Cut the plan from the start, keep the last 3 to 4 weeks as written, and set a time goal one step more conservative than you hoped for. If you have less than half the recommended weeks, treat the race as a training run rather than a goal race.</p>
<p>To see what finish time is realistic today, enter a recent result in the <a href="../race-time-predictor/">race time predictor</a>, and use the <a href="../training-paces/">training pace chart</a> for your easy and workout paces.</p>
</section>
<section class="card cta">
<h2>Build a plan that fits your race date</h2>
<p>The free PacePlanner generator counts back from your race date and builds a week-by-week plan with a pace for every run. Prefer a spreadsheet? The Etsy plans cover couch to 5K up to 50K in Excel and Google Sheets.</p>
<a class="btn" href="../../plan/">Build my free plan</a><a class="btn alt" href="{ETSY_BUNDLE}" rel="noopener">Spreadsheet plans (5K to marathon)</a>
</section>""",
  faq=[("How many weeks do I need to train for a half marathon?", "About 12 weeks if you already run 2 to 3 times a week, and 16 to 20 weeks if you are starting from scratch."),
       ("Can I train for a marathon in 12 weeks?", "Only if you already have a solid base, for example a recent half marathon and regular 40 km weeks. Otherwise 16 to 20 weeks is much safer."),
       ("How long does it take to go from couch to 5K?", "Most beginners need about 9 weeks with three walk/run sessions a week."),
       ("How long should my taper be?", "About 1 week for a 5K or 10K, 2 weeks for a half marathon and 2 to 3 weeks for a marathon.")]))
