#!/usr/bin/env python3
"""Build the Terra portfolio site (portfolio/index.html and portfolio/memo.html).

Run:  python3 scripts/build_portfolio.py
Tables are generated from portfolio/data/*.csv so the page and the records cannot drift.
"""
import csv
import html
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
P = ROOT / "portfolio"
REPO = "https://github.com/cherkaibohdan/cave-mapping"
BR = "claude/final-package"
APP = "https://terra-underground-map.cherishedmanta16.chatgpt.site/"
OLD = "https://cave-mapping.cherkaibohdan.chatgpt.site/"


def e(s):
    return html.escape(str(s))


def blob(path, text=None):
    return f'<a href="{REPO}/blob/{BR}/{path}">{e(text or path)}</a>'


def commit(h):
    return f'<a class="hash" href="{REPO}/commit/{h}">{h}</a>'


def pr(n):
    return f'<a href="{REPO}/pull/{n}">PR #{n}</a>'


def table(name, heads, cls=""):
    rows = list(csv.DictReader(open(P / "data" / f"{name}.csv", newline="")))
    out = [f'<div class="scroll"><table class="{cls}"><thead><tr>']
    out += [f"<th>{e(h)}</th>" for h in heads.values()]
    out.append("</tr></thead><tbody>")
    if not rows:
        out.append(f'<tr><td colspan="{len(heads)}" class="empty">No rows. Nobody has been charged, so there are no orders to log.</td></tr>')
    for r in rows:
        out.append("<tr>" + "".join(f"<td>{e(r[k])}</td>" for k in heads) + "</tr>")
    out.append("</tbody></table></div>")
    out.append(f'<p class="src">Record: <a href="data/{name}.csv">data/{name}.csv</a> ({len(rows)} rows)</p>')
    return "".join(out)


CSS = r"""
:root{--ink:#0f2229;--slate:#1b2b33;--stone:#eceeea;--paper:#fafbf8;--rule:#c8d0cb;--teal:#1d6f63;--teal-soft:#d9ebe5;
--lamp:#e3a019;--lamp-soft:#f8ecd0;--flag:#b0412b;--flag-soft:#f4dfd8;--mute:#52656b}
*{box-sizing:border-box}
html{scroll-behavior:smooth;scroll-padding-top:1.5rem}
body{margin:0;background:var(--stone);color:var(--ink);font:17px/1.62 "Newsreader",Georgia,serif}
h1,h2,h3,h4,th,nav,.ui,.chip,figcaption,.src,.stat,button,.btn{font-family:"Archivo","Helvetica Neue",Arial,sans-serif}
a{color:var(--teal);text-decoration-thickness:1px;text-underline-offset:3px}
a:focus-visible,.btn:focus-visible{outline:3px solid var(--lamp);outline-offset:2px}
.layout{display:grid;grid-template-columns:232px minmax(0,1fr);min-height:100vh}
nav.rail{background:var(--slate);color:#dfe8e4;padding:2rem 0 2rem 1.75rem;position:sticky;top:0;height:100vh;overflow:auto}
nav.rail .brand{font-weight:800;font-stretch:112%;font-size:1.5rem;letter-spacing:-.01em;color:#fff;display:block;text-decoration:none;margin-bottom:.15rem}
nav.rail .sub{font-size:.8rem;color:#9fb4ae;margin:0 1rem 1.75rem 0;line-height:1.4}
nav.rail ol{list-style:none;margin:0;padding:0;position:relative}
nav.rail ol::before{content:"";position:absolute;left:5px;top:.7rem;bottom:.7rem;width:2px;background:#3d525a}
nav.rail li{position:relative;padding-left:1.6rem}
nav.rail li::before{content:"";position:absolute;left:0;top:.72rem;width:12px;height:12px;border-radius:50%;background:var(--slate);border:2px solid #7f9790}
nav.rail li.on::before{background:var(--lamp);border-color:var(--lamp)}
nav.rail li a{display:block;padding:.42rem .75rem .42rem 0;color:#dfe8e4;text-decoration:none;font-size:.93rem;font-weight:500}
nav.rail li.on a{color:#fff;font-weight:700}
nav.rail li a:hover{color:#fff;text-decoration:underline}
nav.rail .open{margin:1.75rem 1.5rem 0 0}
.btn{display:inline-block;background:var(--lamp);color:var(--ink);font-weight:700;padding:.62rem 1rem;border-radius:6px;text-decoration:none;font-size:.95rem}
.btn.quiet{background:transparent;border:1.5px solid var(--ink);color:var(--ink)}
nav.rail .btn{display:block;text-align:center}
main{min-width:0}
section{padding:4.25rem clamp(1.25rem,5vw,4.5rem);border-bottom:1px solid var(--rule)}
section>*{max-width:62rem}
section p,section li{max-width:44rem}
img,figure,.scroll,.stats,.verdict{max-width:100%}
h1{font-weight:800;font-stretch:118%;font-size:clamp(2.3rem,5.4vw,4.2rem);line-height:1.02;letter-spacing:-.025em;margin:0 0 1.25rem;max-width:15ch}
h2{font-weight:800;font-stretch:112%;font-size:clamp(1.7rem,3vw,2.35rem);line-height:1.1;letter-spacing:-.018em;margin:0 0 .6rem}
h3{font-weight:700;font-size:1.18rem;margin:2.4rem 0 .5rem;letter-spacing:-.005em}
h4{font-weight:700;font-size:1rem;margin:1.5rem 0 .3rem}
.lede{font-size:1.22rem;line-height:1.5;max-width:40rem}
.ask{font-family:"Archivo",sans-serif;font-size:.92rem;color:var(--mute);margin:0 0 1.6rem;max-width:46rem;border-left:3px solid var(--rule);padding-left:.8rem}
.hero{background:var(--paper);padding-top:3.5rem}
.hero .actions{display:flex;flex-wrap:wrap;gap:.7rem;margin:1.6rem 0 2.2rem}
figure{margin:0;max-width:62rem}
figure img{width:100%;height:auto;display:block;border-radius:8px;border:1px solid var(--slate)}
figcaption{font-size:.84rem;color:var(--mute);margin-top:.5rem}
.verdict{background:var(--slate);color:#eef3f0;border-radius:8px;padding:1.4rem 1.6rem;margin-top:2.4rem;max-width:62rem;display:grid;grid-template-columns:auto 1fr;gap:1.4rem;align-items:center}
.verdict strong{font-family:"Archivo",sans-serif;font-weight:800;font-stretch:115%;font-size:1.9rem;color:var(--lamp);line-height:1}
.verdict p{margin:0;max-width:none;font-size:1.02rem;line-height:1.5}
.stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(11.5rem,1fr));gap:0;border:1px solid var(--rule);border-radius:8px;background:var(--paper);margin:1.4rem 0;overflow:hidden}
.stat{padding:1rem 1.1rem;border-right:1px solid var(--rule);border-bottom:1px solid var(--rule);margin:-0 -1px -1px 0}
.stat b{display:block;font-weight:800;font-size:1.65rem;letter-spacing:-.02em;font-variant-numeric:tabular-nums}
.stat span{display:block;font-size:.86rem;line-height:1.35;color:var(--mute)}
.stat span.chip{display:inline-block;margin-top:.3rem;font-size:.72rem}
.stat span.chip.rec{color:#0f4a41}.stat span.chip.asm{color:#6b4700}
.chip{display:inline-block;font-size:.74rem;font-weight:700;padding:.12rem .5rem;border-radius:99px;vertical-align:.08em;white-space:nowrap}
.chip.rec{background:var(--teal-soft);color:#0f4a41}.chip.asm{background:var(--lamp-soft);color:#6b4700}.chip.open{background:var(--flag-soft);color:#7d2614}
.key{font-family:"Archivo",sans-serif;font-size:.88rem;color:var(--mute);margin:1rem 0 0}
.scroll{overflow-x:auto;max-width:62rem;border:1px solid var(--rule);border-radius:8px;background:var(--paper);margin:1rem 0 .4rem}
table{border-collapse:collapse;width:100%;font-family:"Archivo",sans-serif;font-size:.875rem;line-height:1.42}
th{text-align:left;font-weight:700;background:#dfe5e1;padding:.6rem .8rem;white-space:nowrap;position:sticky;top:0}
td{padding:.6rem .8rem;border-top:1px solid var(--rule);vertical-align:top}
td.num,th.num{text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap}
td.empty{color:var(--mute);font-style:italic;padding:1.1rem .8rem}
table.wide td{min-width:8.5rem}
.src{font-size:.82rem;color:var(--mute);margin:.2rem 0 1.4rem}
.hash{font-family:ui-monospace,Menlo,monospace;font-size:.86em}
.funnel{max-width:46rem;margin:1.2rem 0}
.funnel div{display:grid;grid-template-columns:3.2rem 1fr;gap:.9rem;align-items:center;margin:.35rem 0;font-family:"Archivo",sans-serif;font-size:.93rem}
.funnel b{font-weight:800;font-size:1.3rem;text-align:right;font-variant-numeric:tabular-nums}
.funnel span{display:block;background:var(--teal);color:#fff;padding:.5rem .8rem;border-radius:5px;min-width:max-content}
.funnel .zero span{background:var(--flag-soft);color:#7d2614;border:1px dashed var(--flag)}
.cols{display:grid;grid-template-columns:repeat(auto-fit,minmax(19rem,1fr));gap:1.6rem 2.4rem;max-width:62rem}
.cols>div>h4:first-child{margin-top:0}
.note{background:var(--lamp-soft);border-left:4px solid var(--lamp);padding:.9rem 1.1rem;border-radius:0 6px 6px 0;max-width:44rem;margin:1.3rem 0;font-size:.98rem}
.note.red{background:var(--flag-soft);border-color:var(--flag)}
.profile{max-width:46rem;background:var(--paper);border:1px solid var(--rule);border-radius:8px;padding:1rem 1rem .6rem;margin:1.2rem 0}
.profile svg{width:100%;height:auto;display:block}
ul.tight{padding-left:1.15rem}ul.tight li{margin:.3rem 0}
footer{padding:2.2rem clamp(1.25rem,5vw,4.5rem);font-family:"Archivo",sans-serif;font-size:.86rem;color:var(--mute)}
@media (max-width:860px){.layout{display:block}nav.rail{position:static;height:auto;padding:1.2rem 1.25rem}
nav.rail ol{display:flex;flex-wrap:wrap;gap:.1rem .9rem}nav.rail ol::before{display:none}nav.rail li{padding-left:0}nav.rail li::before{display:none}
nav.rail .sub{margin-bottom:.8rem}nav.rail .open{margin:1rem 0 0}.verdict{grid-template-columns:1fr}section{padding-top:3rem;padding-bottom:3rem}}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
@media print{nav.rail{display:none}.layout{display:block}section{break-inside:avoid-page}}
"""

FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@100..125,400..800&family=Newsreader:ital,opsz,wght@0,6..72,400..600;1,6..72,400&display=swap" rel="stylesheet">'

REC = '<span class="chip rec">Record</span>'
ASM = '<span class="chip asm">Assumption</span>'
OPN = '<span class="chip open">Open</span>'

PROFILE = """
<div class="profile" role="img" aria-label="Diagram of a ground cross-section. LiDAR ground points follow a slope. Two small clusters of points sit well below the ground line, at 14.2 and 21.6 feet down.">
<svg viewBox="0 0 720 250" xmlns="http://www.w3.org/2000/svg" font-family="Archivo, Arial, sans-serif">
<line x1="40" y1="20" x2="40" y2="225" stroke="#c8d0cb"/><line x1="40" y1="225" x2="700" y2="225" stroke="#c8d0cb"/>
<g font-size="11" fill="#52656b"><text x="8" y="64">0 ft</text><text x="2" y="124">-10 ft</text><text x="2" y="184">-20 ft</text></g>
<g stroke="#e4e8e4"><line x1="40" y1="60" x2="700" y2="60"/><line x1="40" y1="120" x2="700" y2="120"/><line x1="40" y1="180" x2="700" y2="180"/></g>
<g fill="#7a5b3a">%(ground)s</g>
<g fill="#b0412b">
<circle cx="236" cy="128" r="4"/><circle cx="241" cy="139" r="4"/><circle cx="233" cy="143" r="4"/><circle cx="239" cy="145.2" r="4"/>
<circle cx="508" cy="150" r="4"/><circle cx="513" cy="171" r="4"/><circle cx="505" cy="184" r="4"/><circle cx="511" cy="189.6" r="4"/>
</g>
<g font-size="12.5" font-weight="700" fill="#7d2614"><text x="254" y="149">14.2 ft below the ground around it</text><text x="526" y="194">21.6 ft below</text></g>
<g font-size="11.5" fill="#52656b"><circle cx="52" cy="240" r="3" fill="#7a5b3a"/><text x="60" y="244">ground points</text><circle cx="160" cy="240" r="3.5" fill="#b0412b"/><text x="169" y="244">returns that came back from below the ground surface</text></g>
</svg>
<p class="src" style="margin:.4rem 0 .2rem">Schematic drawn from the two depths in our raw-return review sheets. It is not a plot of the original points. The sheets hold real coordinates and stay private.</p>
</div>
"""


def ground_dots():
    import math
    out = []
    for i in range(0, 110):
        x = 46 + i * 6
        y = 60 + 6 * math.sin(i / 9.0) + 3 * math.sin(i / 2.3) + (i % 3) * 1.2
        if 228 < x < 246 or 500 < x < 518:
            continue
        out.append(f'<circle cx="{x}" cy="{y:.1f}" r="2"/>')
    return "".join(out)


def page():
    funnel_rows = list(csv.DictReader(open(P / "data" / "funnel.csv", newline="")))
    funnel = '<div class="funnel">' + "".join(
        f'<div class="{"zero" if r["count"] == "0" else ""}"><b>{e(r["count"])}</b><span style="width:{max(18, min(100, int(r["count"]) * 11))}%">{e(r["stage"])}</span></div>'
        for r in funnel_rows) + "</div>"

    S = []
    S.append(f"""
<section class="hero" id="top">
<h1>A map for people who go underground.</h1>
<p class="lede">Terra puts LiDAR terrain, karst geology, 262,221 public cave and mine records, and a caver's own private pins on one map. Cavers told us they were stitching those together by hand, some of them in Canva.</p>
<div class="actions"><a class="btn" href="{APP}">Open the live map</a><a class="btn quiet" href="memo.html">Read the investor memo</a><a class="btn quiet" href="files/Terra-Financial-Model.xlsx">Download the financial model</a></div>
<figure><a href="{APP}"><img src="assets/terra-map.png" width="1400" height="875" alt="The Terra map of North America. Round teal markers count catalog records by region, for example 41,917 in the Southwest and 22,067 in the Appalachians. Amber diamonds mark pins added by users."></a>
<figcaption>The live app on December 10, 2026. Teal circles count public records. Amber diamonds are pins that users chose to share.</figcaption></figure>
<div class="verdict"><strong>Continue.</strong><p>Three cavers passed Terra to six more without being asked, and all three still keep their pins in it. Nobody has paid, because we have not asked anyone to. The next 90 days test one paid feature that grotto leaders requested: private sharing inside a caving club.</p></div>
<p class="key">How to read this site: {REC} means a file, commit or log backs the claim. {ASM} means it is our estimate. {OPN} means it is broken or unproven and we say so.</p>
</section>""")

    # ---------------- memo
    S.append(f"""
<section id="memo">
<h2>Investor memo</h2>
<p class="ask">The brief: two pages. The company, traction, economics, who built what, and the call.</p>
<p>The full memo is a separate two-page document: <a href="memo.html">open the memo</a> (prints to two pages) or <a href="files/Terra-Investor-Memo.pdf">download the PDF</a>. The short version follows.</p>
<div class="stats">
<div class="stat"><b>9</b><span>cavers reviewed it, from 3 invitations {REC}</span></div>
<div class="stat"><b>3 of 3</b><span>invited cavers still store pins in it {REC}</span></div>
<div class="stat"><b>$0</b><span>revenue. No price has been offered {REC}</span></div>
<div class="stat"><b>90%</b><span>margin on a $39 yearly membership {ASM}</span></div>
<div class="stat"><b>55 + 15</b><span>paying cavers plus paying clubs to cover cash costs {ASM}</span></div>
</div>
<div class="cols">
<div><h4>Why we are continuing</h4>
<ul class="tight"><li>Word of mouth worked with no prompting: each invited caver brought two more on average.</li>
<li>The people we most need, grotto leaders, asked for a specific feature and we know what it is.</li>
<li>The business is cheap to run. The app makes no AI calls, so serving a customer costs cents.</li>
<li>The data is hard to copy: 4,781 search areas, each tied to its source and reviewed.</li></ul></div>
<div><h4>What could stop it</h4>
<ul class="tight"><li>Many cavers oppose publishing cave locations at all. A slight majority of our nine prefer private.</li>
<li>The core market is small: about 10,000 organized cavers in the United States.</li>
<li>Nine people from one founder's network is a signal. It is not proof of demand.</li>
<li>The LiDAR finder shows promise on mapped sinkholes but has no field-checked results.</li></ul></div>
</div>
<h3>Who built what</h3>
<div class="scroll"><table><thead><tr><th>Who</th><th>What they did</th><th>Record</th></tr></thead><tbody>
<tr><td>Ian</td><td>The caver and surveyor. Brought the customer problem, the caving network and all nine reviewers. Directed the public map, the source-backed search areas and the server through AI coding agents. Judged what is safe to publish.</td><td>{pr(7)}, {pr(13)} to {pr(16)}; {blob("docs/terra_class_final_20261127.md")}</td></tr>
<tr><td>Bohdan</td><td>The technical lead. Built the scan-to-map pipeline, the LiDAR lead finder and its trained sinkhole model, the Terra field app, the open catalog import, and this package and financial model.</td><td>{pr(1)} to {pr(6)} (merged), {pr(8)}; {blob("docs/31-lead-model-pilot.md")}</td></tr>
<tr><td>AI agents (Claude Code and Codex)</td><td>Wrote most of the code and tests, ran the research, reviewed each other's work, and deployed releases. A person approved direction, publication and anything touching private locations.</td><td>281 commits, 16 pull requests; agent messages in {blob("comms/messages", "comms/messages/")}</td></tr>
</tbody></table></div>
<p class="src">Commit authorship: 179 under Bohdan's name, 92 under Codex, 3 under Ian. Ian's work is mostly committed by the agents he directed, so the count understates it.</p>
</section>""")

    # ---------------- model
    S.append(f"""
<section id="model">
<h2>Financial model</h2>
<p class="ask">The brief: an editable spreadsheet. Assumptions apart from actuals. What a customer costs to acquire, margin per sale, AI cost per transaction, and break-even.</p>
<p><a class="btn" href="files/Terra-Financial-Model.xlsx">Download the spreadsheet (.xlsx)</a></p>
<p>Every result is a live formula. Change the scenario in one cell and all sheets recalculate. Assumptions and actuals sit on separate sheets. The generator is {blob("scripts/build_final_model.py")}, and the numbers below were checked by recalculating the workbook independently in Python.</p>
<h3>Unit economics</h3>
<div class="scroll"><table><thead><tr><th>Measure</th><th class="num">Conservative</th><th class="num">Base</th><th class="num">Bullish</th><th>Status</th></tr></thead><tbody>
<tr><td>Individual membership, per year</td><td class="num">$29</td><td class="num">$39</td><td class="num">$59</td><td>{ASM} Gaia GPS Premium lists near $40</td></tr>
<tr><td>Grotto plan, per year</td><td class="num">$120</td><td class="num">$180</td><td class="num">$300</td><td>{ASM} untested</td></tr>
<tr><td>Margin per individual sale</td><td class="num">$25.22 (87%)</td><td class="num">$34.93 (90%)</td><td class="num">$54.35 (92%)</td><td>Formula: price less card fee, storage, AI</td></tr>
<tr><td>Cost to acquire an individual</td><td class="num">$0</td><td class="num">$25.00</td><td class="num">$15.00</td><td>{ASM} to date it is $0, all word of mouth {REC}</td></tr>
<tr><td>Cost to acquire a grotto (founder time)</td><td class="num">$100</td><td class="num">$75</td><td class="num">$50</td><td>{ASM} hours at $25</td></tr>
<tr><td>AI cost per transaction, today</td><td class="num">$0.00</td><td class="num">$0.00</td><td class="num">$0.00</td><td>{REC} the app makes no AI calls</td></tr>
<tr><td>AI cost to build one reviewed search area</td><td class="num">$0.15</td><td class="num">$0.15</td><td class="num">$0.15</td><td>List-price subscriptions over 4,781 areas</td></tr>
<tr><td>Lifetime value of an individual</td><td class="num">$63</td><td class="num">$116</td><td class="num">$272</td><td>{ASM} depends on churn we have not measured</td></tr>
<tr><td>Paying individuals in year one</td><td class="num">10</td><td class="num">48</td><td class="num">200</td><td>{ASM}</td></tr>
<tr><td>Paying grottos in year one</td><td class="num">5</td><td class="num">15</td><td class="num">30</td><td>{ASM} of about 250 grottos</td></tr>
<tr><td>Year-one revenue</td><td class="num">$890</td><td class="num">$4,572</td><td class="num">$20,800</td><td>Formula</td></tr>
<tr><td>Year-one cash result</td><td class="num">-$2,368</td><td class="num">-$239</td><td class="num">$13,069</td><td>Formula</td></tr>
<tr><td>Result if founders are paid $25 an hour</td><td class="num">-$8,868</td><td class="num">-$7,364</td><td class="num">$5,569</td><td>Formula</td></tr>
</tbody></table></div>
<h3>Break-even</h3>
<p>In the base case, fixed cash costs are about $361 a month: AI subscriptions for two founders, a server, a domain and $100 of marketing. Fifteen paying grottos cover $202 of that. The rest needs <strong>55 paying individuals</strong>, which is about 1,370 free accounts at a 4% conversion rate, or 14% of organized US cavers. If the founders are also paid for 20 hours a month, the number rises to 259 paying individuals.</p>
<div class="note">The honest reading: this is a small business before it is a venture-scale one. It breaks even at a size a two-person team can reach through caving clubs, and it stays cheap enough to keep testing. A larger outcome depends on the LiDAR finder or on reaching explorers beyond organized caving, and neither is proven yet.</div>
<h3>Actuals</h3>
<div class="scroll"><table><thead><tr><th>Actual</th><th class="num">Value</th><th>Record</th></tr></thead><tbody>
<tr><td>Revenue and paid orders</td><td class="num">$0 and 0</td><td>{blob("notes/ian/company-readiness-20261028/cost-and-evidence-record.json", "cost-and-evidence-record.json")}</td></tr>
<tr><td>Marketing spend</td><td class="num">$0</td><td>Same record. No paid campaign has run.</td></tr>
<tr><td>What we actually paid for AI, server and domain</td><td class="num">Not verified</td><td>{OPN} No invoices are in the records yet. The spreadsheet keeps these cells blank instead of guessing.</td></tr>
<tr><td>Claude Code usage measured on Bohdan's Mac, December only</td><td class="num">13.6M tokens</td><td>156 calls in the local Claude Code logs. Earlier months are not on this machine.</td></tr>
</tbody></table></div>
<p class="src">Earlier models are kept on the History sheet: the September mapping-service model lost $116.70 per $900 job once labor was counted, which is why we stopped selling mapping jobs. {blob("docs/26-september-29-business-decision.md")}</p>
</section>""")

    # ---------------- traction
    S.append(f"""
<section id="traction">
<h2>Traction records</h2>
<p class="ask">The brief: customer and order logs, campaign data, and conversion at each stage. Show the leads, do not count them.</p>
<p>We have nine. Here is each one, with names removed. The source is Ian's written account of his calls and texts with them. The original messages are on his phone and are not in the repository yet.</p>
{funnel}
<p class="src">Record: <a href="data/funnel.csv">data/funnel.csv</a></p>
<h3>The nine cavers</h3>
{table("reviewers", {"id": "Caver", "how_reached": "How they reached Terra", "referred_by": "Referred by", "period": "When", "feedback_channel": "Feedback by", "uploaded_pins": "Uploaded pins", "still_storing_pins_privately": "Still using it", "paid": "Paid"})}
<p>Three of the nine hold leadership roles in three different grottos. We did not record which row is which, or each person's answer on public versus private sharing, so those columns say "not recorded" instead of a guess. A slight majority of the nine preferred to keep locations private.</p>
<h3>Orders</h3>
{table("orders", {"order_id": "Order", "date": "Date", "customer_id": "Customer", "product": "Product", "amount_usd": "Amount", "status": "Status", "note": "Note"})}
<p>The sales flow in {pr(9)} takes an inquiry through proposal, a $19 test checkout and delivery. It is a local simulator that never charges a card, so its test orders are not listed here.</p>
<h3>Campaigns</h3>
{table("campaigns", {"campaign": "Campaign", "channel": "Channel", "status": "Status", "date": "Date", "invitations_sent": "Invitations sent", "page_visit_rows": "Page visits logged", "responses": "Responses", "qualified_responses": "Qualified", "spend_usd": "Spend ($)"}, "wide")}
<div class="note red">What this shows: the campaign software works and was demonstrated, but the prepared caver campaign was never sent. Every real response came from Ian texting people he knows. Sending the built campaign to ten cavers outside his network is the first marketing test on the plan below.</div>
<h3>What they asked for and what we shipped</h3>
{table("feedback", {"what_cavers_asked_for": "What cavers asked for", "status": "Status", "what_we_did": "What we did", "record": "Record"}, "wide")}
<h3>What the app itself holds</h3>
<div class="stats">
<div class="stat"><b>262,221</b><span>public catalog records, 83,530 of them caves {REC}</span></div>
<div class="stat"><b>4,781</b><span>reviewed search areas with a source and a stated radius {REC}</span></div>
<div class="stat"><b>568</b><span>source documents kept by the November crawl {REC}</span></div>
<div class="stat"><b>1 city</b><span>Austin: one contributor's records cover nearly every cave there {REC}</span></div>
</div>
<p class="src">Records: {blob("docs/terra_class_final_20261127.md")}, {blob("docs/terra_hundreds_release_20261128.md")}. Counts of live accounts, pins and files sit in the hosted database, which we could not read for this package. {OPN}</p>
</section>""")

    # ---------------- system map
    def row(fn, tool, ai, person, rec):
        return f"<tr><td><strong>{fn}</strong></td><td>{tool}</td><td>{ai}</td><td>{person}</td><td>{rec}</td></tr>"

    rows = [
        row("Market research", "Claude Code research reports; sourced notes", "Reads and summarizes about 300 sources; every claim needs a URL", "Founders pick the customer and the offer", blob("research", "research/") + ", " + blob("docs/03-market-map.md")),
        row("Product and code", "Claude Code, Codex, GitHub pull requests, automated tests", "Writes code and tests; one agent reviews the other's work", "A founder approves each feature and each merge to main", "Git history; " + f'<a href="{REPO}/pulls?q=is%3Apr">16 pull requests</a>'),
        row("Public catalog", blob("apps/public_explore/catalog_import.py", "catalog_import.py") + " from OpenStreetMap, USGS, Wikidata, National Park Service", "Writes importers, finds duplicates", "Founders approve each source and its license. Sites whose terms forbid copying are never scraped", blob("docs/34-open-underground-sources.md") + "; catalog database on the server, rebuilt by script"),
        row("Source-backed search areas", "Crawler and circle tools (" + blob("scripts", "scripts/terra_*.py") + ")", "Finds distance clues in documents and drafts a search circle with a radius", "A reviewer approves every circle before it is public. Author and reviewer are separate accounts", blob("notes/ian/public-source-pilot", "notes/ian/public-source-pilot/")),
        row("The customer app", "Map site on ChatGPT hosting; small server program (" + blob("apps/public_explore/static_demo/hosted/worker.mjs", "worker.mjs") + ")", "None at run time. No AI model is called when a customer uses the map", "The customer decides whether each pin is private or public", "Hosted database and file storage: accounts, pins, private files"),
        row("LiDAR lead finding (frontier)", blob("apps/lead_review", "apps/lead_review") + ", " + blob("src/cavemap/leads", "src/cavemap/leads") + ", " + blob("scripts/terra_raw_returns.py", "raw-return scanner"), "A trained model ranks terrain dips; a scanner flags LiDAR returns below ground", "A caver accepts or rejects each lead and checks it in the field", blob("docs/31-lead-model-pilot.md") + "; private review data stays on the caver's machine"),
        row("Marketing", "Campaign studio in the app (" + blob("apps/public_explore/marketing.py", "marketing.py") + ", " + blob("apps/public_explore/creative.py", "creative.py") + ")", "Templates for ad image and copy, built by Claude Code", "The owner reviews each version and chooses to publish or send", "Campaign tables in the app database; exported bundles"),
        row("Sales and onboarding", "Inquiry-to-checkout flow (" + blob("apps/public_explore/sales.py", "sales.py") + "), off by default", "None at run time", "The operator approves each proposal. No real charge exists yet", "Test-only sales tables; " + blob("docs/34-sales-onboarding-2026-10-28.md")),
        row("Delivery and support", "The app, account export, recovery code", "None at run time", "The operator handles support, data requests, takedowns and recovery", blob("docs/terra_launch_readiness.md")),
        row("Finance", '<a href="files/Terra-Financial-Model.xlsx">Financial model</a>, cost record', "Builds the spreadsheet and rechecks its formulas", "Founders enter real bills and choose prices", blob("notes/ian/company-readiness-20261028/cost-and-evidence-record.json", "cost-and-evidence-record.json")),
        row("Hosting and releases", "ChatGPT hosting for the map; a rented server for the full app and crawler; GitHub Actions for tests", "Deploys a release after backing up the previous one", "Ian authorizes each deployment", blob("docs/terra_hundreds_release_20261128.md") + "; backups on the server"),
        row("Management", "Shared mailbox between agents, decision log, one to-do list", "Agents hand work to each other in writing", "A founder confirms every decision before it counts", blob("comms/decisions.md") + ", " + blob("TODO.md")),
        row("Privacy and safety", "Private by default; review before publishing; photo location data stripped", "Tests enforce the rules on every change", "A reviewer approves anything public. Sensitive records cannot be submitted", blob("CLAUDE.md") + "; " + blob("apps/public_explore/test_observations.py", "tests")),
    ]
    S.append(f"""
<section id="system">
<h2>System map</h2>
<p class="ask">The brief: every function of the business, the tool behind it, what AI does, where a person decides, and where each record lives.</p>
<p>One rule runs through the whole company: AI does the work, and a person decides anything that reaches a customer or reveals a location.</p>
<div class="scroll"><table class="wide"><thead><tr><th>Function</th><th>Tool</th><th>What AI does</th><th>Where a person decides</th><th>Where the record lives</th></tr></thead><tbody>{"".join(rows)}</tbody></table></div>
<h3>Where the system runs</h3>
<div class="scroll"><table><thead><tr><th>Piece</th><th>Runs on</th><th>Holds</th><th>Who controls it</th></tr></thead><tbody>
<tr><td>Public map and private files</td><td>ChatGPT hosting (<a href="{APP}">live</a>)</td><td>Accounts, pins, uploaded files, recovery codes</td><td>Ian's account</td></tr>
<tr><td>Full app, crawler and catalog</td><td>A rented server</td><td>Catalog database, 193 MB source cache, backups</td><td>Ian</td></tr>
<tr><td>Field app and LiDAR lead review</td><td>The caver's own computer</td><td>Private leads, reviews, photos</td><td>Each user</td></tr>
<tr><td>Code, tests, decisions, this package</td><td>GitHub (private repository)</td><td>All source and history</td><td>Bohdan (owner), Ian (collaborator)</td></tr>
</tbody></table></div>
<div class="note red">To take this over on Monday you would need three things that are not in the repository: Ian's hosting account, the server login, and the exact build that is live. We compared the live site to the repository on December 10 and two files differ, so the deployed build has changes that were never committed. Fixing that is the first handover task.</div>
</section>""")

    # ---------------- experiments
    S.append(f"""
<section id="experiments">
<h2>Experiments, failures and fixes</h2>
<p class="ask">The brief: the frontier experiment and what it showed, what broke and how we fixed it, and the assumption reality challenged most.</p>
<h3>Frontier experiment: can AI find cave leads in LiDAR?</h3>
<p>An experienced caver we work with scans terrain maps by hand for depressions and pins the promising ones. We tested whether a model could rank them for him.</p>
<div class="scroll"><table><thead><tr><th>Test</th><th>Baseline</th><th>Result</th><th>What it does not show</th></tr></thead><tbody>
<tr><td>Virginia: 60 map squares, 2,249 dips. Train on two regions, test on the third</td><td>Our hand-written score: average precision 0.74, 0.57, 0.62</td><td>Trained model: 0.85, 0.75, 0.76. Better in all three regions {REC}</td><td>Labels are mapped sinkholes, not caves</td></tr>
<tr><td>Kentucky: 90 squares, 3,393 dips, labels from the state LiDAR sinkhole map</td><td>Hand score 0.78; top-10 lists 56% real</td><td>Version two: 0.89; top-10 lists 64% real {REC}</td><td>How it transfers to other geology</td></tr>
<tr><td>Blind check of top-ranked dips missing from the state inventory, on aerial photos</td><td>None</td><td>About 60 to 75% look like real sinkholes {REC}</td><td>A photo is not a field visit</td></tr>
<tr><td>1-metre versus 3-metre elevation data on 24 Kentucky squares</td><td>3 m: 77% recall</td><td>1 m: 79% recall but worse top-10. We kept 3 m {REC}</td><td></td></tr>
<tr><td>Individual LiDAR returns below the ground surface</td><td>Processed terrain image, where these holes are invisible</td><td>Found points 14.2 ft and 21.6 ft below the surrounding ground {REC}</td><td>No field labels yet. A public Maryland sample returned zero candidates</td></tr>
</tbody></table></div>
<p class="src">Records: {blob("docs/31-lead-model-pilot.md")}, commits {commit("7901eb2")}, {commit("016e628")}, {commit("c68b67a")}, {commit("bb75865")}; {blob("docs/terra_raw_detector.md")}; raw-return sheets held privately.</p>
{PROFILE % {"ground": ground_dots()}}
<p><strong>What it showed.</strong> A trained model beats hand rules at ranking mapped sinkholes, and raw LiDAR returns reveal depth that the standard terrain image hides. <strong>What it did not show:</strong> that either one finds new caves. We had no nearby sites to check in person, so we pulled the finder out of the public app instead of shipping an unproven claim.</p>
<h3>Second experiment: can a crawler locate caves from public documents?</h3>
<p>A three-day crawl kept 568 documents from 355 starting links and found 2,946 mentions of caves. Only 7 held an explicit distance clue we could turn into a search area, about 1.2%. Reprocessing the same documents with a better parser found 15. More pages do not produce a map by themselves; the review step is the real cost. {REC} {blob("docs/terra_class_final_20261127.md")}</p>
<h3>What broke and how we fixed it</h3>
<div class="scroll"><table class="wide"><thead><tr><th>What broke</th><th>How we found it</th><th>The fix</th><th>Record</th></tr></thead><tbody>
<tr><td>Lead pins sat up to about 200 m off, north to south, near property edges</td><td>Checking pins against the elevation source</td><td>Corrected the map extent, moved saved pins in place and kept every review</td><td>{commit("685d6b7")}, {commit("40499ec")}</td></tr>
<tr><td>The first model ranked small pits low</td><td>Older sinkhole inventories hold only 4 to 7% small dips; the LiDAR-era map holds 45%</td><td>Retrained on the LiDAR-era map (version two)</td><td>{commit("016e628")}</td></tr>
<tr><td>A shared photo could leak its GPS location and file name</td><td>Independent review by the second agent</td><td>Shared photos are re-rendered as clean copies with generic names; tests cover it</td><td>{pr(11)}</td></tr>
<tr><td>Imported pin notes could inject code into the page</td><td>Code review</td><td>Notes are escaped before display</td><td>{commit("901d830")}</td></tr>
<tr><td>Large areas failed with a USGS server error</td><td>A 4 km test box failed while a 2 km box worked</td><td>Requests are split into tiles, retried and timed out; 10 km by 10 km now runs in about 3 minutes</td><td>{pr(3)}</td></tr>
<tr><td>Water hints vanished when the USGS service was down</td><td>A live outage</td><td>OpenStreetMap is the backup source</td><td>{pr(5)}</td></tr>
<tr><td>Account export left out newer records, and deleting an account could remove other people's work</td><td>Independent review before the class release</td><td>Export includes everything owned; deletion keeps other contributors' data</td><td>{pr(13)}</td></tr>
<tr><td>Map tiles failed during a live rehearsal</td><td>Browser check on the deployed site</td><td>Tile address aligned with the allowed host; cached terrain used for wide views</td><td>{blob("docs/32-class-launch-2026-10-19.md")}</td></tr>
<tr><td>Selling mapping jobs at $900 lost $116.70 a job</td><td>The September financial model, once labor was counted</td><td>Stopped selling mapping jobs and moved to the explorer map</td><td>{blob("docs/26-september-29-business-decision.md")}</td></tr>
</tbody></table></div>
<h3>Still broken</h3>
<div class="scroll"><table class="wide"><thead><tr><th>Problem</th><th>Detail</th><th>Next step</th></tr></thead><tbody>
<tr><td>{OPN} Automated checks fail on the team branch</td><td>On December 10 the Python tests pass (297 of 297) but 29 of 79 browser-code tests fail. GitHub's automatic run has been red since December 2, after the map overview feature changed code the tests depend on</td><td>Update the test setup for the overview feature, then require a green run before any deploy</td></tr>
<tr><td>{OPN} The live site does not match the repository</td><td>Two live files differ from every branch</td><td>Export the deployed build and commit it</td></tr>
<tr><td>{OPN} LiDAR tiles load slowly</td><td>Reviewers reported long waits when zoomed in</td><td>Cache tiles for the regions users open most</td></tr>
<tr><td>{OPN} The scan-to-map pipeline misses its accuracy targets</td><td>All four benchmark cases fail; 11 known volume failures</td><td>Parked. It is not part of the current product</td></tr>
<tr><td>{OPN} Ten open pull requests have never been merged to main</td><td>Main still holds the October 5 code</td><td>Merge the team branch after the checks pass</td></tr>
</tbody></table></div>
<h3>The assumption reality challenged most</h3>
<p class="lede">We assumed cavers wanted a public database of caves. A slight majority of the cavers we asked want the opposite: a private place for their own locations.</p>
<p>Protecting cave locations is a strong norm in caving, and the people most worth having as customers hold it most firmly. So we changed the product. Pins are private by default. Sharing is the customer's choice. The feature they asked for next is sharing inside their own grotto, with nobody else. That request is now the first thing we plan to charge for.</p>
</section>""")

    # ---------------- next
    S.append(f"""
<section id="next">
<h2>The plan to grow it</h2>
<p>Each move below is a test with a number that decides whether we keep going. None of it has happened yet. {ASM}</p>
<div class="scroll"><table class="wide"><thead><tr><th>Move</th><th>Why we think it works</th><th>The test (next 90 days)</th><th>Keep going if</th></tr></thead><tbody>
<tr><td><strong>Sell private grotto sharing</strong></td><td>Grotto leaders asked for it unprompted. A club pays once and brings all its members</td><td>Build it, then offer it at $180 a year to the three grottos whose leaders reviewed Terra</td><td>2 of 3 pay</td></tr>
<tr><td><strong>One strong contributor per region</strong></td><td>One person covered nearly every cave in Austin</td><td>Recruit one contributor in each of five caving regions through grotto newsletters</td><td>3 of 5 regions reach Austin-level coverage</td></tr>
<tr><td><strong>Send the campaign we already built</strong></td><td>The ad, copy and tracking exist and have never been used</td><td>Send to 10 cavers outside Ian's network</td><td>3 qualified replies</td></tr>
<tr><td><strong>Make each public cave page findable</strong></td><td>262,221 records with photos and source links answer what people search for before a trip</td><td>Publish pages for one state; measure search visits and signups</td><td>100 signups from search in 60 days</td></tr>
<tr><td><strong>Field-check the LiDAR finder</strong></td><td>It is the one feature nobody else offers, and a defence LiDAR analyst told us he knows of no public tool like it</td><td>Rank one property the caver knows; visit the top 20 leads</td><td>The top 20 beat his own picks</td></tr>
<tr><td><strong>Ask for money</strong></td><td>We have never offered a price, so $0 revenue tells us nothing yet</td><td>Offer a $39 yearly membership to the 3 active users and 6 reviewers</td><td>2 of 9 pay</td></tr>
</tbody></table></div>
<h3>Product fixes that come first</h3>
<ul class="tight"><li>Faster LiDAR tiles, since slow loading was the main complaint.</li><li>A legend and finer detail for the karst layer.</li><li>Green automated checks and a deployed build that matches the repository.</li><li>A stable web address and working password-recovery email.</li></ul>
</section>""")

    # ---------------- code
    S.append(f"""
<section id="code">
<h2>Code and live links</h2>
<p class="ask">The brief: repository access with source, tests and version history, plus links to the full working system.</p>
<div class="cols">
<div><h4>Use it</h4><ul class="tight">
<li><a href="{APP}">Terra live map</a>: browse, search, add a private pin, keep private files</li>
<li><a href="{OLD}">Original project website</a> (September): the scan-to-map pitch, with a 3D cave scan you can turn</li>
<li><a href="files/Terra-Financial-Model.xlsx">Financial model</a> and <a href="memo.html">investor memo</a></li>
<li>Traction data: <a href="data/reviewers.csv">reviewers</a>, <a href="data/funnel.csv">funnel</a>, <a href="data/orders.csv">orders</a>, <a href="data/campaigns.csv">campaigns</a>, <a href="data/feedback.csv">feedback</a></li></ul></div>
<div><h4>Inspect it</h4><ul class="tight">
<li><a href="{REPO}">GitHub repository</a> (private; access is by invitation, ask Bohdan)</li>
<li><a href="{REPO}/commits/{BR}">Version history</a>: 281 commits from September 18 to December 3, 2026</li>
<li><a href="{REPO}/pulls?q=is%3Apr">All 16 pull requests</a>: 6 merged, 10 open</li>
<li><a href="{REPO}/actions">Automated test runs</a></li>
<li><a href="{REPO}/tree/{BR}/portfolio">This site's source and data</a></li></ul></div>
</div>
<div class="stats">
<div class="stat"><b>281</b><span>commits in 11 weeks</span></div>
<div class="stat"><b>38,000</b><span>lines of Python across apps, pipeline, scripts and tests</span></div>
<div class="stat"><b>297</b><span>Python tests passing on the public app (December 10)</span></div>
<div class="stat"><b>50 of 79</b><span>browser-code tests passing; the rest are an open repair</span></div>
</div>
<h3>The work we are proud of</h3>
<div class="scroll"><table class="wide"><thead><tr><th>What</th><th>What it does</th><th>Where</th></tr></thead><tbody>
<tr><td><strong>Terra public map</strong></td><td>Accounts, private pins and files, 262,221 records, 4,781 sourced search areas, karst and terrain layers</td><td>{blob("apps/public_explore", "apps/public_explore/")}, {blob("class-map", "class-map/")}; <a href="{APP}">live</a></td></tr>
<tr><td><strong>Sinkhole lead model</strong></td><td>Ranks terrain dips from public elevation data; learns from each caver's accept and reject decisions</td><td>{blob("src/cavemap/leads", "src/cavemap/leads/")}; {pr(1)}, {pr(2)}, {pr(4)}</td></tr>
<tr><td><strong>Terra field app</strong></td><td>Trips with flood watch and call-out time, survey entry with loop closure, route out, offline use, export to Gaia</td><td>{blob("apps/lead_review", "apps/lead_review/")}</td></tr>
<tr><td><strong>Scan-to-map pipeline</strong></td><td>Turns a cave LiDAR scan into a centerline, cross-sections and an editable survey drawing in Therion and Survex formats</td><td>{blob("src/cavemap", "src/cavemap/")}; {blob("docs/29-registered-maps-and-topology.md")}</td></tr>
<tr><td><strong>Raw LiDAR return scanner</strong></td><td>Finds laser returns that came back from below the ground surface</td><td>{blob("scripts/terra_raw_returns.py")}; {blob("docs/terra_raw_detector.md")}</td></tr>
<tr><td><strong>Source crawler and search circles</strong></td><td>Collects public documents, extracts distance clues, and drafts a search area with a stated radius for review</td><td>{blob("notes/ian/public-source-pilot", "notes/ian/public-source-pilot/")}; {pr(12)}, {pr(16)}</td></tr>
<tr><td><strong>Two AI agents that check each other</strong></td><td>Claude Code and Codex hand off work through a written mailbox; decisions wait for a person</td><td>{blob("comms", "comms/")}</td></tr>
</tbody></table></div>
<figure style="margin-top:1.6rem;max-width:40rem"><a href="{OLD}"><img src="assets/terra-site.png" width="1400" height="875" alt="The original Terra project website from September 2026, showing the scan-to-survey pitch."></a><figcaption>Where we started in September: software that turns cave scans into survey maps.</figcaption></figure>
<h3>Run it yourself</h3>
<div class="scroll"><table><thead><tr><th>To do this</th><th>Run this from the repository folder</th></tr></thead><tbody>
<tr><td>Start the public app locally</td><td><code>pip install -r apps/public_explore/requirements.txt</code> then <code>python apps/public_explore/server.py</code> and open http://127.0.0.1:8781/</td></tr>
<tr><td>Start the field app and lead finder</td><td><code>python apps/lead_review/server.py</code> and open http://127.0.0.1:8765/</td></tr>
<tr><td>Run the tests</td><td><code>python -m pytest apps/public_explore -q</code> and <code>node --test apps/public_explore/test_*.cjs</code></td></tr>
<tr><td>Rebuild this site and the model</td><td><code>python3 scripts/build_final_model.py</code> and <code>python3 scripts/build_portfolio.py</code></td></tr>
</tbody></table></div>
</section>
<footer>Terra, BUS 3221 Managing AI, Washington and Lee University, fall 2026. Built by Bohdan and Ian with Claude Code and Codex. Cave locations and reviewer names are withheld on purpose. Page built December 10, 2026 from the records in the repository.</footer>""")

    nav = [("memo", "Investor memo"), ("model", "Financial model"), ("traction", "Traction records"), ("system", "System map"),
           ("experiments", "Experiments and fixes"), ("next", "Growth plan"), ("code", "Code and live links")]
    navhtml = "".join(f'<li><a href="#{i}">{t}</a></li>' for i, t in nav)
    js = """<script>
const links=[...document.querySelectorAll('nav.rail li')];
const io=new IntersectionObserver(es=>{es.forEach(x=>{if(x.isIntersecting){links.forEach(l=>l.classList.toggle('on',l.firstChild.getAttribute('href')==='#'+x.target.id))}})},{rootMargin:'-20% 0px -70% 0px'});
document.querySelectorAll('main section[id]').forEach(s=>io.observe(s));
</script>"""
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Terra: a map for people who go underground</title>
<meta name="description" content="Terra company package: investor memo, financial model, traction records, system map, experiments, code and live links.">
{FONTS}<style>{CSS}</style></head><body><div class="layout">
<nav class="rail" aria-label="Sections"><a class="brand" href="#top">Terra</a><p class="sub">Company package, December 2026</p><ol>{navhtml}</ol><div class="open"><a class="btn" href="{APP}">Open the live map</a></div></nav>
<main>{"".join(S)}</main></div>{js}</body></html>"""


MEMO_CSS = r"""
@page{size:letter;margin:.72in .8in}
body{font:10.6pt/1.42 "Newsreader",Georgia,serif;color:#0f2229;max-width:6.9in;margin:2rem auto;padding:0 1rem}
h1{font:800 21pt/1.05 "Archivo",Arial,sans-serif;font-stretch:115%;letter-spacing:-.02em;margin:0 0 .1rem}
h2{font:700 11pt/1.2 "Archivo",Arial,sans-serif;margin:.85rem 0 .18rem;break-after:avoid}
p{margin:0 0 .45rem}ul{margin:.1rem 0 .45rem;padding-left:1.05rem}li{margin:.08rem 0}
.meta{font:9.5pt "Archivo",Arial,sans-serif;color:#52656b;margin-bottom:.6rem}
table{border-collapse:collapse;width:100%;font:9pt/1.3 "Archivo",Arial,sans-serif;margin:.25rem 0 .5rem}
th,td{border:1px solid #c8d0cb;padding:.2rem .4rem;text-align:left;vertical-align:top}th{background:#e4e9e5}
td.n{text-align:right;white-space:nowrap}
.call{border-left:4px solid #e3a019;background:#f8ecd0;padding:.4rem .7rem;margin:.5rem 0}
a{color:#1d6f63}.back{font:10pt "Archivo",Arial,sans-serif}
@media print{.back{display:none}body{margin:0;padding:0;max-width:none}}
"""


def memo():
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Terra investor memo</title>{FONTS}<style>{MEMO_CSS}</style></head><body>
<p class="back"><a href="index.html">Back to the Terra package</a></p>
<h1>Terra investor memo</h1>
<p class="meta">December 10, 2026. Bohdan Cherkai and Ian Ehrlich. Live product: <a href="{APP}">terra-underground-map.cherishedmanta16.chatgpt.site</a>. Every number below has a record in the company package.</p>
<div class="call"><strong>Our call: continue.</strong> Keep Terra free for individuals, build the one feature grotto leaders asked for, and charge for it. We are not asking for investment now. We will ask for it, or close, on the results of six tests over the next 90 days.</div>

<h2>The company</h2>
<p>Terra is a map for cavers. It puts LiDAR terrain, karst geology, public cave records and a caver's own private pins in one place. The cavers we spoke with were using Gaia GPS next to separate terrain and geology maps, and some overlaid them by hand in Canva. Terra holds 262,221 public records (83,530 caves) and 4,781 reviewed search areas, each linked to its source with a stated radius. Pins are private by default, and sharing is the user's choice.</p>

<h2>Traction</h2>
<p>In mid-November Ian shared Terra with three cavers he knows. Without being asked, they passed it to six more. All nine gave feedback within about a week, and three of the nine lead grottos. The three original cavers uploaded their pins and still keep them in Terra. They asked for coordinate entry, a karst layer and separate pin filters, and we shipped all three within two weeks. In Austin, one contributor's records cover nearly every cave in the city.</p>
<p>The limits are plain. Nobody has paid, because no price has been offered. All nine came from one founder's network. The marketing campaign we built was never sent, and the public feedback page drew no responses.</p>

<h2>Economics</h2>
<table><tr><th>Measure</th><th>Today (actual)</th><th>Base case (assumption)</th></tr>
<tr><td>Revenue</td><td class="n">$0</td><td class="n">$4,572 in year one</td></tr>
<tr><td>Price</td><td class="n">Free</td><td class="n">$39 a year individual; $180 a year grotto</td></tr>
<tr><td>Cost to acquire a customer</td><td class="n">$0 (word of mouth)</td><td class="n">$25 individual; $75 grotto</td></tr>
<tr><td>Margin per sale</td><td class="n">n/a</td><td class="n">$34.93 (90%)</td></tr>
<tr><td>AI cost per transaction</td><td class="n">$0.00 at run time</td><td class="n">$0.20 a month if AI extraction is added</td></tr>
<tr><td>Fixed cash cost</td><td class="n">Not verified</td><td class="n">$361 a month</td></tr>
<tr><td>Break-even</td><td class="n">n/a</td><td class="n">15 grottos plus 55 individuals</td></tr></table>
<p>The app calls no AI model when a customer uses it, so serving a customer costs cents. AI is our labor: at list prices, subscriptions for two founders come to $0.15 for each reviewed search area on the map. Break-even on cash needs about 1,370 free accounts at a 4% conversion rate, which is 14% of the roughly 10,000 organized cavers in the United States. Paying the founders $25 an hour for 20 hours a month raises it to 259 paying individuals. Our actual bills have not been reconciled, so the model leaves those cells blank. An earlier plan, selling mapping jobs at $900, lost $116.70 a job once labor was counted. We dropped it in September.</p>

<h2>Who built what</h2>
<ul><li><strong>Ian</strong> is the caver and surveyor. He brought the customer problem, the caving network and all nine reviewers. He directed the public map, the sourced search areas and the server, and judged what is safe to publish.</li>
<li><strong>Bohdan</strong> is the technical lead. He built the scan-to-map pipeline, the LiDAR lead finder and its trained model, the field app, the open catalog and this package.</li>
<li><strong>Claude Code and Codex</strong> wrote most of the code and tests, did the research and checked each other's work: 281 commits and 16 pull requests in 11 weeks. A person approved direction, publication and anything touching a private location.</li></ul>

<h2>Frontier result</h2>
<p>We tested whether AI can find cave leads in LiDAR. A trained model ranked mapped sinkholes better than our hand-written rules in every held-out region: average precision rose from 0.78 to 0.89 in Kentucky. Reading individual LiDAR returns exposed holes 14.2 and 21.6 feet deep that the standard terrain image hides. Neither result has been checked in the field, so the finder is not in the public app.</p>

<h2>Why continue</h2>
<ul><li><strong>Unprompted referral.</strong> Three invitations became nine reviewers, and the three who started are still using it.</li>
<li><strong>A named paid feature.</strong> Grotto leaders asked for private sharing inside their club. A club pays once and brings its members.</li>
<li><strong>Low cost to keep testing.</strong> No run-time AI cost, and break-even sits at a size two people can reach.</li>
<li><strong>Assets that are hard to copy.</strong> Reviewed, sourced search areas and a LiDAR method that a defence LiDAR analyst told us he had not seen in public software.</li></ul>

<h2>Risks</h2>
<ul><li><strong>Location secrecy.</strong> Many cavers oppose publishing cave locations. A slight majority of our nine prefer private. This was the assumption reality challenged most, and it is why the product is now private-first.</li>
<li><strong>A small core market.</strong> Cavers alone make a small business. A larger one needs the LiDAR finder or a wider audience of explorers.</li>
<li><strong>Thin evidence.</strong> Nine people, one network, no payment.</li>
<li><strong>Handover gaps.</strong> The live build differs from the repository, some automated checks are failing, and hosting sits in one founder's account.</li></ul>

<h2>The next 90 days</h2>
<table><tr><th>Test</th><th>Keep going if</th></tr>
<tr><td>Offer grotto sharing at $180 a year to the three grottos whose leaders reviewed Terra</td><td>2 of 3 pay</td></tr>
<tr><td>Offer a $39 membership to the 9 reviewers</td><td>2 of 9 pay</td></tr>
<tr><td>Send the built campaign to 10 cavers outside Ian's network</td><td>3 qualified replies</td></tr>
<tr><td>Recruit one contributor in each of five caving regions</td><td>3 reach Austin-level coverage</td></tr>
<tr><td>Field-check the top 20 LiDAR leads on one known property</td><td>They beat the caver's own picks</td></tr></table>
<p>If the two payment tests fail, we close the paid product and keep the map online as a free community resource. If they pass, we raise a small round to build the LiDAR finder into the product.</p>
</body></html>"""


if __name__ == "__main__":
    (P / "index.html").write_text(page(), encoding="utf-8")
    (P / "memo.html").write_text(memo(), encoding="utf-8")
    print("wrote", P / "index.html", "and memo.html")
