#!/usr/bin/env python3
"""Builds the static portfolio pages. Run: python3 build.py  (no dependencies)."""
import os, html

ROOT = os.path.dirname(os.path.abspath(__file__))
NAME = "Delfia Putri Yanda"
EMAIL = "delfiaputri4@gmail.com"
LINKEDIN = "https://www.linkedin.com/in/delfiaayanda"
FONTS = ("https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;500;600"
         "&family=Source+Serif+4:ital,opsz,wght@0,8..60,400;0,8..60,500;0,8..60,600;1,8..60,400&display=swap")

NAV = [("index.html", "Home"), ("about.html", "About"), ("projects.html", "Projects"),
       ("experience.html", "Experience"), ("contact.html", "Contact")]


def page(fname, title, desc, body, current=None, depth=0):
    p = "../" * depth
    nav = "".join(
        f'<a href="{p}{h}"' + (' aria-current="page"' if h == current else "") + f">{t}</a>"
        for h, t in NAV)
    out = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<meta name="author" content="{NAME}">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{FONTS}">
<link rel="stylesheet" href="{p}css/style.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-head"><div class="wrap">
<a class="brand" href="{p}index.html">{NAME}</a>
<nav class="nav" aria-label="Main">{nav}</nav>
</div></header>
<main id="main">
{body}
</main>
<footer class="site-foot"><div class="wrap">
<div>{NAME}<br>Supply chain and business operations automation</div>
<div><a href="mailto:{EMAIL}">{EMAIL}</a><br><a href="{LINKEDIN}" rel="me noopener">LinkedIn</a></div>
</div></footer>
</body>
</html>
"""
    with open(os.path.join(ROOT, fname), "w", encoding="utf-8") as f:
        f.write(out)
    print("wrote", fname)


# ---------------------------------------------------------------- charts (data from the workbook, fictional)
HEALTH = [("Critical", 96, "var(--crit)"), ("Low", 153, "var(--low)"), ("Healthy", 620, "var(--ok)"),
          ("Overstock", 87, "var(--over)"), ("Non-moving", 44, "var(--dead)")]


def chart_health():
    W, H, x0 = 760, 120, 0
    tot = sum(v for _, v, _ in HEALTH)
    bars, labs, x = [], [], 0
    for n, v, c in HEALTH:
        w = W * v / tot
        bars.append(f'<rect x="{x:.1f}" y="30" width="{w-2:.1f}" height="34" fill="{c}"/>')
        if w > 60:
            labs.append(f'<text class="val" x="{x+6:.1f}" y="52" fill="#fff" style="fill:#fff">{v/tot*100:.1f}%</text>')
        x += w
    # label row beneath, spaced evenly to avoid overlap
    lx = 0
    for i, (n, v, c) in enumerate(HEALTH):
        px = i * (W / 5)
        labs.append(f'<rect x="{px:.0f}" y="84" width="10" height="10" fill="{c}"/>'
                    f'<text class="lab" x="{px+16:.0f}" y="94">{n}</text>'
                    f'<text class="val" x="{px+16:.0f}" y="110">{v} positions</text>')
    return (f'<svg viewBox="0 0 {W} {H}" role="img" aria-labelledby="t1 d1">'
            f'<title id="t1">Inventory health distribution</title>'
            f'<desc id="d1">Share of 1,000 store-SKU positions by health class: Critical 9.6%, Low 15.3%, Healthy 62.0%, '
            f'Overstock 8.7%, Non-moving 4.4%.</desc>'
            f'<text class="lab" x="0" y="18">Share of 1,000 store-SKU positions, projected basis</text>'
            + "".join(bars) + "".join(labs) + "</svg>")


MONTHS = ["Dec-25", "Jan-26", "Feb-26", "Mar-26", "Apr-26", "May-26", "Jun-26", "Jul-26", "Aug-26", "Sep-26", "Oct-26", "Nov-26", "Dec-26"]
ACTUAL = [51074, 31767, 36033, 53161, 34079, 31352, 41233, 35590, 43911, 35434, 36130, 29964]
SES = [None] * 6 + [44596.4, 34869.9, 43857.4, 35098.8, 35199.4, 26608.9] + [40749.3]


def chart_forecast():
    W, H = 760, 300
    L, R, T, B = 52, 26, 20, 38
    ymax = 60000
    def X(i): return L + (W - L - R) * i / (len(MONTHS) - 1)
    def Y(v): return T + (H - T - B) * (1 - v / ymax)
    g = []
    for t in range(0, 60001, 20000):
        g.append(f'<line class="axis" x1="{L}" x2="{W-R}" y1="{Y(t):.1f}" y2="{Y(t):.1f}"/>'
                 f'<text class="lab" x="{L-8}" y="{Y(t)+4:.1f}" text-anchor="end">{t//1000}k</text>')
    for i, m in enumerate(MONTHS):
        if i % 2 == 0 or i == 12:
            g.append(f'<text class="lab" x="{X(i):.1f}" y="{H-14}" text-anchor="middle">{m}</text>')
    act = " ".join(f"{X(i):.1f},{Y(v):.1f}" for i, v in enumerate(ACTUAL))
    ses = " ".join(f"{X(i):.1f},{Y(v):.1f}" for i, v in enumerate(SES) if v)
    dots = "".join(f'<circle cx="{X(i):.1f}" cy="{Y(v):.1f}" r="3" fill="var(--navy)"/>' for i, v in enumerate(ACTUAL))
    dots2 = "".join(f'<circle cx="{X(i):.1f}" cy="{Y(v):.1f}" r="3" fill="var(--paper)" stroke="var(--blue)" stroke-width="1.5"/>'
                    for i, v in enumerate(SES) if v)
    lab = (f'<text class="val" x="{X(12)-6:.1f}" y="{Y(SES[12])-10:.1f}" text-anchor="end">Dec-26 forecast: 40,749</text>')
    key = (f'<line x1="{L}" x2="{L+26}" y1="12" y2="12" stroke="var(--navy)" stroke-width="2"/>'
           f'<text class="lab" x="{L+32}" y="16">Actual units</text>'
           f'<line x1="{L+130}" x2="{L+156}" y1="12" y2="12" stroke="var(--blue)" stroke-width="2" stroke-dasharray="5 4"/>'
           f'<text class="lab" x="{L+162}" y="16">Exponential smoothing (validation, then forecast)</text>')
    return (f'<svg viewBox="0 0 {W} {H}" role="img" aria-labelledby="t2 d2">'
            f'<title id="t2">Actual versus forecast monthly network demand</title>'
            f'<desc id="d2">Monthly units sold across 20 fictional stores from December 2025 to November 2026, with one-step-ahead '
            f'exponential smoothing forecasts for June to November 2026 and a flat forecast for December 2026.</desc>'
            + "".join(g) + key +
            f'<polyline points="{act}" fill="none" stroke="var(--navy)" stroke-width="2"/>{dots}'
            f'<polyline points="{ses}" fill="none" stroke="var(--blue)" stroke-width="2" stroke-dasharray="5 4"/>{dots2}{lab}</svg>')


REGIONS = [("Sumatra", 150, 40.0), ("West Java", 100, 29.0), ("Eastern Indonesia", 150, 28.0),
           ("Jabodetabek", 350, 20.9), ("Central & East Java", 250, 18.0)]


def chart_regions():
    W, rowh, L = 760, 34, 170
    H = 30 + rowh * len(REGIONS)
    out = [f'<text class="lab" x="0" y="14">Share of positions that are Critical or Low, by region</text>']
    for i, (n, pos, pct) in enumerate(REGIONS):
        y = 30 + i * rowh
        w = (W - L - 190) * pct / 40.0
        out.append(f'<text class="lab" x="0" y="{y+18}" style="fill:var(--ink)">{n}</text>'
                   f'<rect x="{L}" y="{y+4}" width="{w:.1f}" height="20" fill="var(--navy)"/>'
                   f'<text class="val" x="{L+w+8:.1f}" y="{y+19}">{pct:.1f}%</text>'
                   f'<text class="lab" x="{W-4}" y="{y+19}" text-anchor="end">{pos} positions</text>')
    return (f'<svg viewBox="0 0 {W} {H}" role="img" aria-labelledby="t3 d3"><title id="t3">Inventory risk by region</title>'
            f'<desc id="d3">Sumatra 40.0%, West Java 29.0%, Eastern Indonesia 28.0%, Jabodetabek 20.9%, Central and East Java 18.0%.</desc>'
            + "".join(out) + "</svg>")


# ---------------------------------------------------------------- pages
def home():
    body = f"""
<div class="wrap">
<div class="grid hero">
  <div class="txt">
    <h1>{NAME}</h1>
    <p class="role">Supply chain and business operations automation specialist</p>
    <p class="lede">I work on stock, distribution and reporting: finding where inventory is out of balance, and building repeatable reports so the next decision starts from clean numbers.</p>
    <p>I currently work as a Stock Analyst and Distribution Staff at PT Erajaya Swasembada Tbk. My background is in International Relations (GPA 3.82/4.00), and my automation work is done in collaboration with AI tools rather than as a software engineer.</p>
    <p class="small"><a href="projects.html">See projects</a> &nbsp; <a href="contact.html">Contact</a></p>
  </div>
  <div class="pic"><img src="assets/img/portrait.jpg" width="427" height="585" alt="Portrait of {NAME}"></div>
</div>
</div>

<div class="wrap">
<section><div class="grid">
  <div class="sec-head"><h2>Selected work</h2></div>
  <div class="sec-body">
  <ul class="ledger">
    <li>
      <div><h3><a href="projects/inventory-planning.html">Inventory allocation, forecasting and replenishment planning</a></h3>
      <p>An Excel planning model that forecasts demand, classifies stock health, allocates warehouse stock to stores and proposes supplier orders.</p></div>
      <div class="meta"><span class="tag fict">Demonstration, fictional data</span></div>
      <div class="meta">Excel, Power Query (M), DAX, Power BI specification</div>
    </li>
    <li>
      <div><h3><a href="projects/cobalt-supply-chain-research.html">Child labour in the DRC cobalt supply chain</a></h3>
      <p>A published journal article and an ESG case brief on due diligence gaps in artisanal cobalt mining.</p></div>
      <div class="meta"><span class="tag">Research, published 2025</span></div>
      <div class="meta">Global Production Network framework, UNGP, OECD due diligence guidance</div>
    </li>
  </ul>
  <p class="small" style="margin-top:1rem">Work from my employer is not published here. Operational data from current work is confidential.</p>
  </div>
</div></section>

<section><div class="grid">
  <div class="sec-head"><h2>Areas of work</h2></div>
  <div class="sec-body">
  <dl class="facts">
    <dt>Supply chain operations</dt><dd>Stock and distribution operations.</dd>
    <dt>Inventory planning</dt><dd>Replenishment logic, reorder points, safety stock and days of cover.</dd>
    <dt>Inventory health</dt><dd>Classifying positions as critical, low, healthy, overstock or non-moving.</dd>
    <dt>Reporting and analytics</dt><dd>Excel and Google Sheets models, Tableau reports, Power BI fundamentals.</dd>
    <dt>AI-assisted automation</dt><dd>Python-based reporting workflows designed, scheduled and debugged together with AI tools.</dd>
    <dt>Enterprise systems</dt><dd>SAP S/4HANA 1909 and Blue Yonder.</dd>
  </dl>
  </div>
</div></section>

<section><div class="grid">
  <div class="sec-head"><h2>Contact</h2></div>
  <div class="sec-body"><p><a href="mailto:{EMAIL}">{EMAIL}</a><br><a href="{LINKEDIN}" rel="me noopener">linkedin.com/in/delfiaayanda</a></p></div>
</div></section>
</div>
"""
    page("index.html", f"{NAME} | Supply chain and business operations automation",
         "Portfolio of Delfia Putri Yanda: inventory planning, stock reporting, and AI-assisted workflow automation for supply chain operations.",
         body, "index.html")


def about():
    body = f"""
<div class="wrap">
<div class="proj-head"><h1>About</h1>
<p class="lede">I came into supply chain through international political economy and stayed because the work is concrete: stock is either where it needs to be or it isn't.</p></div>
<section><div class="grid">
  <div class="sec-head"><h2>Background</h2></div>
  <div class="sec-body">
  <p>I studied International Relations at UPN “Veteran” Yogyakarta, with coursework in public policy, global governance, international political economy and research methods. I graduated with a GPA of 3.82/4.00 and received the LPPM UPN “Veteran” Yogyakarta Student Research Grant in 2025.</p>
  <p>My first jobs were in administration, audit support and customer operations. They taught me how documents, cases and records move through an organisation. In June 2026 I moved into stock analysis and distribution at PT Erajaya Swasembada Tbk., where the same habits apply to inventory and transfers.</p>
  <p>On the technical side I use SAP S/4HANA 1909, Blue Yonder, Tableau, Excel and Google Sheets, and I know Power BI at a fundamentals level. I build Python-based reporting automation by working with AI tools: I define the business rules and the checks, the AI helps write and troubleshoot the code. I am not a software engineer, and I describe my work that way.</p>
  </div>
</div></section>
<section><div class="grid">
  <div class="sec-head"><h2>Research</h2></div>
  <div class="sec-body">
  <p>My research looks at child labour in cobalt supply chains in the Democratic Republic of the Congo. It produced a journal article and an ESG case brief, and it is why I read supply chains as systems of accountability as well as flows of goods.</p>
  <p><a href="projects/cobalt-supply-chain-research.html">Read about the research</a></p>
  </div>
</div></section>
<section><div class="grid">
  <div class="sec-head"><h2>Education and credentials</h2></div>
  <div class="sec-body">
  <dl class="facts">
    <dt>Degree</dt><dd>Bachelor of Social Science in International Relations, UPN “Veteran” Yogyakarta. GPA 3.82/4.00.</dd>
    <dt>Research grant</dt><dd>LPPM UPN “Veteran” Yogyakarta Student Research Grant, 2025.</dd>
    <dt>English</dt><dd>EF SET score 73/100, level C2 Proficient (CEFR), awarded 5 September 2025.</dd>
    <dt>Course</dt><dd>HP LIFE, Agile Project Management (certificate of completion).</dd>
  </dl>
  <figure style="max-width:260px"><div class="frame"><img src="assets/img/efset-c2.jpg" width="546" height="773" alt="EF SET English certificate showing 73/100, C2 Proficient" loading="lazy"></div>
  <figcaption>EF SET certificate, 5 September 2025.</figcaption></figure>
  </div>
</div></section>
<section><div class="grid">
  <div class="sec-head"><h2>Professional interests</h2></div>
  <div class="sec-body">
  <ul class="plain">
    <li>Replenishment logic that planners can read and challenge.</li>
    <li>Inventory health measures that separate shortage, overstock and dead stock.</li>
    <li>Reports that refresh from source data without manual rework.</li>
    <li>Responsible sourcing and due diligence in global supply chains.</li>
  </ul>
  </div>
</div></section>
</div>
"""
    page("about.html", f"About | {NAME}",
         "Background, education, research and professional interests of Delfia Putri Yanda.", body, "about.html")


def experience():
    body = f"""
<div class="wrap">
<div class="proj-head"><h1>Experience</h1>
<p class="lede">Three roles since late 2025, moving from customer operations to audit support to stock analysis.</p></div>
<section><div class="grid">
  <div class="sec-head"><h2>Professional</h2></div>
  <div class="sec-body">
  <div class="role-entry"><div class="when">June 2026 to present</div><div>
    <h3>Stock Analyst and Distribution Staff</h3><div class="org">PT Erajaya Swasembada Tbk.</div>
    <p>Stock analysis and distribution support. Working in SAP S/4HANA, Blue Yonder, Tableau and Excel.</p>
    <p class="small">Operational details from this role are confidential and are not shown on this site.</p></div></div>
  <div class="role-entry"><div class="when">December 2025 to May 2026</div><div>
    <h3>Internal Audit, Compliance and Administrative Support</h3><div class="org">Ministry of Trade of Indonesia</div>
    <ul class="plain"><li>Reviewed 30 to 120+ documents a day for data validation and regulatory cross-checking.</li>
    <li>Supported four audit cycles through structured documentation and record management.</li></ul></div></div>
  <div class="role-entry"><div class="when">September to November 2025</div><div>
    <h3>Customer Operations Officer</h3><div class="org">Teleperformance Indonesia</div>
    <ul class="plain"><li>Handled 60 to 123+ customer inquiries a day while keeping case documentation accurate.</li></ul></div></div>
  </div>
</div></section>
<section><div class="grid">
  <div class="sec-head"><h2>Earlier operational roles</h2></div>
  <div class="sec-body">
  <div class="role-entry"><div class="when">2025</div><div><h3>Inventory reporting and daily administration</h3><div class="org">Agoge</div>
    <p>Maintained inventory reporting and daily operational administration across 92+ items.</p></div></div>
  <div class="role-entry"><div class="when">2023</div><div><h3>Sales administration and stock opname reporting</h3><div class="org">MOI Group</div>
    <p>Sales administration, stock opname reporting and data entry for multi-platform online food sales.</p></div></div>
  </div>
</div></section>
<section><div class="grid">
  <div class="sec-head"><h2>Leadership</h2></div>
  <div class="sec-body">
  <div class="role-entry"><div class="when">University</div><div><h3>Chairperson, Student Council</h3>
    <p>Directed 31 projects and reviewed 589+ official letters.</p></div></div>
  <div class="role-entry"><div class="when">University</div><div><h3>Secretary, KSM Diplomacy Studies</h3>
    <p>Coordinated 11 projects, drafted 200+ letters and MoUs, and built the organisation’s digital archive.</p></div></div>
  <div class="figrow" style="max-width:560px;margin-top:1.5rem">
    <figure><div class="frame"><img src="assets/img/leadership-chair.jpg" width="341" height="432" alt="Student Council chairperson announcement graphic" loading="lazy"></div><figcaption>Chairperson announcement.</figcaption></figure>
    <figure><div class="frame"><img src="assets/img/leadership-secretary.jpg" width="232" height="328" alt="Secretary announcement graphic" loading="lazy"></div><figcaption>Secretary announcement.</figcaption></figure>
  </div>
  </div>
</div></section>
</div>
"""
    page("experience.html", f"Experience | {NAME}",
         "Work experience of Delfia Putri Yanda: stock analysis, audit support, customer operations and leadership.",
         body, "experience.html")


def contact():
    body = f"""
<div class="wrap">
<div class="proj-head"><h1>Contact</h1>
<p class="lede">The quickest way to reach me is email. I am glad to talk about stock analysis, reporting automation or supply chain research.</p></div>
<section><div class="grid">
  <div class="sec-head"><h2>Where to find me</h2></div>
  <div class="sec-body">
  <dl class="facts">
    <dt>Email</dt><dd><a href="mailto:{EMAIL}">{EMAIL}</a></dd>
    <dt>LinkedIn</dt><dd><a href="{LINKEDIN}" rel="me noopener">linkedin.com/in/delfiaayanda</a></dd>
  </dl>
  </div>
</div></section>
</div>
"""
    page("contact.html", f"Contact | {NAME}", "Contact details for Delfia Putri Yanda.", body, "contact.html")


def projects():
    body = f"""
<div class="wrap">
<div class="proj-head"><h1>Projects</h1>
<p class="lede">Each project is labelled by what it is: professional work, research, or a demonstration built on fictional data.</p></div>
<section><div class="grid">
  <div class="sec-head"><h2>Index</h2></div>
  <div class="sec-body">
  <ul class="ledger">
    <li>
      <div><h3><a href="projects/inventory-planning.html">Inventory allocation, forecasting and replenishment planning</a></h3>
      <p>Demand forecasting, inventory health classes, store allocation from a regional warehouse, and supplier purchasing, in one Excel model with a Power BI specification.</p></div>
      <div class="meta"><span class="tag fict">Demonstration</span><br>Fictional retailer and data. Not employer work.</div>
      <div class="meta">Excel, Power Query (M), DAX, Python used for independent checks</div>
    </li>
    <li>
      <div><h3><a href="projects/cobalt-supply-chain-research.html">Child labour in the DRC cobalt supply chain</a></h3>
      <p>Journal article in Jurnal Pena Wimaya (2025) and a ten-page ESG case brief.</p></div>
      <div class="meta"><span class="tag">Research</span><br>Published, 2025.</div>
      <div class="meta">Global Production Network framework, UN Global Compact, UNGP, OECD due diligence guidance</div>
    </li>
  </ul>
  <div class="notice" style="margin-top:2rem"><strong>On employer work.</strong> Reports I build at PT Erajaya Swasembada Tbk. use internal stock and delivery data. I do not publish that data, so no employer reports appear here. The demonstration project above shows the same kind of thinking on invented data.</div>
  </div>
</div></section>
</div>
"""
    page("projects.html", f"Projects | {NAME}",
         "Inventory planning demonstration and published supply chain research by Delfia Putri Yanda.", body, "projects.html")


def docnav(items):
    li = "".join(f'<li><a href="#{i}">{t}</a></li>' for i, t in items)
    return f'<nav class="docnav" aria-label="On this page"><ol>{li}</ol></nav>'


def inventory():
    items = [("question", "The question"), ("scope", "Scope and my role"), ("data", "Data"), ("method", "Method"),
             ("results", "Results"), ("limits", "Limits"), ("files", "Files")]
    fdir = "../files/inventory-planning/"
    body = f"""
<div class="wrap">
<div class="proj-head">
  <span class="tag fict">Demonstration, fictional data</span>
  <h1>Inventory allocation, forecasting and replenishment planning</h1>
  <p class="lede">One workbook that answers three planning questions for a retail network: what will sell, where should warehouse stock go, and what should be ordered from suppliers.</p>
</div>
<div class="grid">
<div class="docnav-col">{docnav(items)}</div>
<div class="doc">
<div class="notice"><strong>Everything here is fictional.</strong> The retailer (VoltaMart), its 20 stores, 7 suppliers, 50 products and all sales are invented. This is not employer work and does not describe any company’s operations. Figures below are properties of the simulated data only.</div>

<section id="question"><h2>The question</h2>
<p>Stock can be short in one store and excessive in another at the same time. A planner needs one consistent view: which store-product positions are at risk, how much regional warehouse stock can cover them, and what has to be bought because the warehouse cannot.</p>
<p>The model works that out in sequence, so each answer uses the one before it.</p></section>

<section id="scope"><h2>Scope and my role</h2>
<dl class="facts">
  <dt>Type</dt><dd>Personal demonstration project. Fictional consumer-electronics retailer in Indonesia.</dd>
  <dt>Planning date</dt><dd>23 November 2026, with 12 months of weekly history.</dd>
  <dt>My contribution</dt><dd>Defined the planning rules, built the workbook and its documentation, and specified the Power BI report. Built in collaboration with AI tools.</dd>
  <dt>Tools</dt><dd>Excel (formula-driven), Power Query (M), DAX, Python for an independent recomputation of the results.</dd>
</dl></section>

<section id="data"><h2>Data</h2>
<div class="tablewrap"><table><thead><tr><th>Table</th><th>Grain</th><th class="n">Rows</th></tr></thead><tbody>
<tr><td>Historical sales</td><td>Store, SKU, week</td><td class="n">51,000</td></tr>
<tr><td>Inventory snapshot</td><td>Store, SKU (on hand, reserved, inbound)</td><td class="n">1,000</td></tr>
<tr><td>Regional warehouse stock and open purchase orders</td><td>SKU / purchase order</td><td class="n">50 / 14</td></tr>
<tr><td>Master data</td><td>20 stores, 7 suppliers, 50 products with MOQ and case pack</td><td class="n"></td></tr>
</tbody></table></div>
<p>The history includes category seasonality, product trends, promotion spikes, and intermittent and dormant items, so that the methods are tested on uneven demand.</p></section>

<section id="method"><h2>Method</h2>
<h3>1. Forecast</h3>
<p>Weekly sales are rolled into months and converted to an average daily rate, so four-week and five-week months compare fairly. Three statistical methods were compared with a rolling one-step-ahead test over months 7 to 12, each using only earlier months: a 3-month moving average, a weighted moving average, and simple exponential smoothing (alpha 0.3, fixed). None of these is machine learning.</p>
<div class="tablewrap"><table><thead><tr><th>Method</th><th class="n">MAE</th><th class="n">RMSE</th><th class="n">WAPE</th><th class="n">Bias</th></tr></thead><tbody>
<tr><td>Moving average</td><td class="n">6.25</td><td class="n">10.55</td><td class="n">16.9%</td><td class="n">-2.8%</td></tr>
<tr><td>Weighted moving average</td><td class="n">6.18</td><td class="n">10.42</td><td class="n">16.7%</td><td class="n">-3.2%</td></tr>
<tr class="sel"><td>Exponential smoothing (selected)</td><td class="n">5.95</td><td class="n">10.07</td><td class="n">16.1%</td><td class="n">-0.9%</td></tr>
</tbody></table></div>
<p>Exponential smoothing had the lowest WAPE, by about 0.6 to 0.8 points. That margin is small, and a different seed, alpha or window could change the winner. The model does not claim any improvement over an existing process.</p>
<h3>2. Inventory position and health</h3>
<p>Available stock is on hand minus reserved. The projected position adds inbound stock. Safety stock, reorder point and target stock come from forecast demand, transit time and demand variability. Each position then falls into one class, checked in this order: Non-moving (stock but no sales in 3 months), Critical (projected zero, or under 2 days of cover), Low (below reorder point), Overstock (over 90 days of cover), otherwise Healthy.</p>
<h3>3. Allocation</h3>
<p>Only Critical and Low positions create a need. Each store receives a priority score from urgency (55%), its share of demand for that SKU (25%) and store tier (20%). Within each SKU, stock fills the highest-ranked stores up to their reorder point first, then moves toward target with whatever remains. A live check confirms that no SKU is allocated more than the warehouse has available. The trade-off is explicit: when stock is scarce, low-ranked stores may receive nothing until new stock arrives.</p>
<h3>4. Purchasing</h3>
<p>The network position counts warehouse stock not yet allocated, usable store stock, and open purchase orders. An order is proposed only when that position is at or below the network reorder point, then raised to the supplier’s minimum order quantity and rounded up to case packs.</p></section>

<section id="results"><h2>Results on the simulated data</h2>
<figure>{chart_health()}
<figcaption>Inventory health, 1,000 store-SKU positions. 249 positions (24.9%) are Critical or Low while 131 are Overstock or Non-moving. Source: Executive Dashboard sheet of the workbook.</figcaption></figure>
<figure>{chart_forecast()}
<figcaption>Monthly network demand. Weekly sales are assigned to months by their Monday, so some months hold five weeks and others four; the planning model uses daily rates to correct for this.</figcaption></figure>
<figure>{chart_regions()}
<figcaption>Critical or Low positions as a share of all positions in each region.</figcaption></figure>
<div class="tablewrap"><table><thead><tr><th>Measure</th><th class="n">Value</th></tr></thead><tbody>
<tr><td>Inventory on hand</td><td class="n">23,566 units, IDR 34.0 Bn</td></tr>
<tr><td>Average days of cover</td><td class="n">17.5</td></tr>
<tr><td>Shelf stockout rate</td><td class="n">5.0%</td></tr>
<tr><td>Warehouse allocation fill rate</td><td class="n">81.9% (5,058 of 6,173 units)</td></tr>
<tr><td>Warehouse-constrained SKUs</td><td class="n">10</td></tr>
<tr><td>Proposed purchases</td><td class="n">15 SKUs, 13,223 units, IDR 23.3 Bn</td></tr>
</tbody></table></div>
<h3>Checking the numbers</h3>
<p>A Reconciliation sheet compares 20 live Excel measures against an independent Python recomputation from the raw tables. All 20 match. The sheet also has an input column for the matching Power BI card values.</p></section>

<section id="limits"><h2>Limits</h2>
<ul class="plain">
<li>No Power BI report file (.pbix) exists. Power BI Desktop was not available while building, so the CSV tables, Power Query scripts, DAX measures, theme, data model and page specifications were written but have not been run in Power BI Desktop. Small fixes should be expected on first load.</li>
<li>The forecast holds the latest daily rate flat. It has no seasonality or trend term and no method for intermittent demand.</li>
<li>Safety stock uses an assumed coefficient of variation rather than a measured one.</li>
<li>All inputs are invented, so the results show that the logic works, not how a real network would behave.</li>
</ul></section>

<section id="files"><h2>Files</h2>
<ul class="plain">
<li><a href="{fdir}Inventory_Allocation_Forecasting_Planning.xlsx">Inventory_Allocation_Forecasting_Planning.xlsx</a> (4.8 MB, 13 sheets including methodology and reconciliation)</li>
<li><a href="{fdir}Inventory_Planning_Methodology.md">Methodology</a></li>
<li><a href="{fdir}Data_Model_Documentation.md">Data model documentation</a></li>
<li><a href="{fdir}Report_Page_Specifications.md">Power BI page specifications</a></li>
<li><a href="{fdir}PowerBI_Setup_Guide.md">Power BI setup guide</a></li>
<li><a href="{fdir}All_Queries.m.txt">Power Query (M) scripts</a>, <a href="{fdir}Measures.dax.txt">DAX measures</a>, <a href="{fdir}Inventory_Planning_Theme.json">theme</a></li>
</ul></section>

<div class="pagelink"><a href="../projects.html">All projects</a><a href="cobalt-supply-chain-research.html">Next: cobalt research</a></div>
</div></div></div>
"""
    page("projects/inventory-planning.html", f"Inventory planning model (demonstration) | {NAME}",
         "A fictional-data Excel model for demand forecasting, inventory health, store allocation and supplier purchasing, with a Power BI specification.",
         body, "projects.html", depth=1)


def cobalt():
    items = [("question", "The question"), ("scope", "Scope and my role"), ("findings", "Findings"),
             ("brief", "ESG case brief"), ("relevance", "Why it matters to my work")]
    body = f"""
<div class="wrap">
<div class="proj-head">
  <span class="tag">Research, published 2025</span>
  <h1>Child labour in the DRC cobalt supply chain</h1>
  <p class="lede">A journal article and an ESG case brief on why corporate commitments on child labour do not always reach artisanal mines.</p>
</div>
<div class="grid">
<div class="docnav-col">{docnav(items)}</div>
<div class="doc">
<section id="question"><h2>The question</h2>
<p>The Democratic Republic of the Congo supplies most of the world’s cobalt, a material used in batteries. Part of that output comes from artisanal and small-scale mining, where labour conditions are hard to monitor. The article asks who is responsible for children’s rights when a mineral passes through many tiers of suppliers before it reaches a global brand.</p></section>

<section id="scope"><h2>Scope and my role</h2>
<dl class="facts">
  <dt>Output</dt><dd>“Cobalt Supply Chains: Global Responsibility for Children’s Rights in the DRC”, Jurnal Pena Wimaya (Jurnal Ilmu Hubungan Internasional), Vol. 5 No. 2, July 2025.</dd>
  <dt>Also</dt><dd>ESG Case Brief: Child Labour in Cobalt Supply Chains (DRC), ten pages, shared on LinkedIn.</dd>
  <dt>Method</dt><dd>Qualitative analysis using the Global Production Network framework, based on a literature review of reports, academic literature and policy documents.</dd>
</dl>
<figure style="max-width:260px"><div class="frame"><img src="../assets/img/pena-wimaya-cover.jpg" width="266" height="441" alt="Cover of Jurnal Pena Wimaya Vol. 5 No. 2, July 2025" loading="lazy"></div>
<figcaption>Jurnal Pena Wimaya, Vol. 5 No. 2, July 2025.</figcaption></figure></section>

<section id="findings"><h2>Findings</h2>
<ul class="plain">
<li>The DRC supplies more than 60% of global cobalt and holds about 48% of global reserves, roughly 4 million metric tonnes.</li>
<li>An estimated 15 to 30% of production comes from artisanal and small-scale mining.</li>
<li>Weak regulatory oversight raises the risk of labour exploitation.</li>
<li>Supply chain complexity limits transparency and accountability.</li>
<li>Stronger ESG integration is needed for responsible sourcing.</li>
</ul></section>

<section id="brief"><h2>ESG case brief</h2>
<p>The brief applies three frameworks to the same case: the UN Global Compact (human rights and labour), the UN Guiding Principles on Business and Human Rights, and the OECD Due Diligence Guidance. It looks at the distance between corporate commitments and conditions in the artisanal sector, including limited implementation of human rights due diligence, weak risk identification and traceability, and gaps in monitoring and remediation.</p>
<figure style="max-width:420px"><div class="frame"><img src="../assets/img/esg-case-brief.jpg" width="342" height="180" alt="Title slide of the ESG case brief on child labour in cobalt supply chains" loading="lazy"></div>
<figcaption>Title slide of the case brief.</figcaption></figure></section>

<section id="relevance"><h2>Why it matters to my work</h2>
<p>The research is about visibility: you cannot manage what you cannot trace. That is the same concern behind stock reporting, where a status that nobody can see is a status that nobody can act on. The research also gives me a working vocabulary for supplier due diligence and responsible sourcing.</p></section>

<div class="pagelink"><a href="inventory-planning.html">Previous: inventory planning</a><a href="../projects.html">All projects</a></div>
</div></div></div>
"""
    page("projects/cobalt-supply-chain-research.html", f"Cobalt supply chain research | {NAME}",
         "Published article and ESG case brief on child labour in the DRC cobalt supply chain by Delfia Putri Yanda.",
         body, "projects.html", depth=1)


if __name__ == "__main__":
    os.makedirs(os.path.join(ROOT, "projects"), exist_ok=True)
    home(); about(); experience(); contact(); projects(); inventory(); cobalt()
