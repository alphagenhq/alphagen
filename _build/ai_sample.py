"""Curated Advisor Intelligence sample editions (Thursday, Dec 10, 2026).
Rendered statically into the home and /institutional previews and fed as JSON to the
interactive sample on /institutional. Every figure comes from the AlphaGen desk's
sourced notes for Dec 8-10, 2026: the Federal Reserve FOMC statement (Dec. 9), BLS
CPI (Dec. 10) and Employment Situation (Dec. 4), BEA, FRED (Treasury yields, real
yield, reserves, TGA, Brent/WTI, initial claims), Freddie Mac (via FRED), the Bank of
Canada, the ECB, and company releases (Synopsys, lululemon, Synchrony)."""
import html, json
E = html.escape

DATE = "Thursday, Dec 10, 2026"

SAMPLE = {
  "date": DATE,
  "am": {
    "edition": "Pre-Market",
    "time": "Before the open",
    "subject": "November CPI at 8:30 a.m., the morning after a unanimous Fed hike",
    "oneline": "The Fed raised rates a quarter point to 4%–4.25% yesterday on a 12–0 vote, and November CPI at 8:30 a.m. is the first inflation read since.",
    "stats": [
      {"k": "Fed funds", "v": "4–4.25%", "c": "+25 bp, 12–0 vote", "d": ""},
      {"k": "Oct. CPI", "v": "+0.4%", "c": "core +0.3%", "d": ""},
      {"k": "2-yr", "v": "4.83%", "c": "Dec. 8", "d": ""},
      {"k": "10-yr", "v": "5.01%", "c": "Dec. 8", "d": ""},
      {"k": "Brent", "v": "$101.36", "c": "+$6.17, Dec. 8", "d": "up"},
      {"k": "Payrolls", "v": "−6,000", "c": "unemployment 4.0%", "d": "dn"},
    ],
    "happened": [
      "<b>The Fed hiked into a flat jobs market.</b> The FOMC voted 12–0 to raise its target range a quarter point to 4%–4¼%, saying activity is expanding at a strong pace and inflation remains elevated. November payrolls were essentially unchanged (−6,000) with unemployment at 4.0%.",
      "<b>CPI is the day's main event.</b> BLS publishes November CPI and real earnings at 8:30 a.m. ET. The baseline: October CPI rose 0.4% and 0.3% excluding food and energy, and real hourly pay was flat because wages and prices both rose 0.4%.",
      "<b>The tightening is global.</b> The Bank of Canada also raised rates on Dec. 9, by 25 bp to 2.75%, and ECB board member Philip Lane said a December increase would bring the ECB's cumulative hikes this year to 0.75 point.",
    ],
    "means": "Central banks are still leaning against inflation even as hiring stalls. Today's CPI shows whether that pressure is broadening or fading, so read the core number before the headline.",
    "deep": [
      {"kick": "Lead story · deep dive", "h": "Why this CPI print carries unusual weight",
       "p": [
         "The official record into this morning shows a Fed that just tightened into flat payrolls, with every major inflation gauge still above its goal. October PCE prices were up 3.8% from a year earlier, 3.3% excluding food and energy, and third-quarter growth was revised up to 4.3% at an annual rate.",
         "That combination of strong output, stalled hiring and sticky prices is the setup for today. <b>Energy is the swing factor:</b> if pump prices fell into November, the headline can look softer than the trend. Core and shelter are the lines that tell you whether the Fed's job is actually getting easier.",
       ],
       "bottom": "Expect a headline that may flatter. The read that matters for client conversations is core inflation and shelter."},
    ],
    "qa": [
      {"q": "Will today's CPI report change what the Fed does?", "a": "No single report decides it.", "b": "The Fed just raised its range to 4%–4¼% and said inflation remains elevated. The useful read is November against October's 0.4% rise, with the focus on core prices. Either way, the Fed has shown it will act, which is what keeps long-run inflation in check.", "n": "October CPI +0.4%; core +0.3% (BLS)."},
      {"q": "Are interest rates still going up?", "a": "They just did, by a quarter point.", "b": "The FOMC voted 12–0 on Dec. 9. The upside for savers is real: cash and short-term Treasuries pay more than they did a year ago.", "n": "2-yr Treasury 4.83%, 10-yr 5.01% on Dec. 8 (FRED)."},
      {"q": "Are oil prices coming down?", "a": "Not yet.", "b": "Brent jumped $6.17 to $101.36 on Dec. 8. Fuel is where inflation hits household budgets first, which is why energy is the swing factor in today's report. Energy prices are volatile in both directions, so one week rarely sets the trend.", "n": "Brent $101.36, WTI $84.21 on Dec. 8 (FRED)."},
    ],
    "table_title": "On the calendar",
    "table": [
      ["8:30 a.m.", "November CPI and real earnings", "First inflation read since the hike (BLS)"],
      ["10:00 a.m.", "Quarterly Services Survey", "A check on services spending (Census)"],
      ["Jan. 13, 2027", "December CPI", "Next inflation report, 8:30 a.m. ET"],
    ],
  },
  "pm": {
    "edition": "At the Close",
    "time": "After the bell",
    "subject": "Gasoline pulled CPI below zero. Core didn't follow.",
    "oneline": "November CPI slipped 0.1% as gasoline fell 8.6%, but core still rose 0.2% and prices are up 3.7% from a year ago, a day after the Fed's unanimous quarter-point hike.",
    "stats": [
      {"k": "CPI, Nov.", "v": "−0.1%", "c": "after +0.4% in Oct.", "d": "dn"},
      {"k": "CPI, 12-mo", "v": "3.7%", "c": "not seas. adjusted", "d": ""},
      {"k": "Core CPI", "v": "+0.2%", "c": "2.9% over 12 mo.", "d": ""},
      {"k": "Fed funds", "v": "4–4.25%", "c": "+25 bp, 12–0", "d": ""},
      {"k": "10-yr", "v": "4.92%", "c": "from 5.01%, Dec. 9", "d": ""},
      {"k": "Mortgage", "v": "7.23%", "c": "30-yr, from 7.21%", "d": ""},
    ],
    "happened": [
      "<b>Headline CPI fell 0.1%</b> in November, after +0.4% in October and +0.6% in September. Gasoline (−8.6%) was the largest contributor, and the energy index fell 4.6%.",
      "<b>Core kept rising.</b> Prices outside food and energy rose 0.2%, a step down from 0.3% in each of the prior three months. Shelter rose 0.4%, food 0.5% and food at home 0.6%.",
      "<b>Bonds rallied on the hike. Mortgages didn't.</b> The 10-year eased to 4.92% on Dec. 9 from 5.01%, but Freddie Mac's 30-year rate rose to 7.23%.",
    ],
    "means": "One cheap month at the pump doesn't change the trend the Fed is fighting. For clients, the practical signals are higher cash yields, still-elevated borrowing costs, and grocery and housing bills that are still climbing.",
    "deep": [
      {"kick": "Lead story · deep dive", "h": "A cooler headline that isn't a cool-down",
       "p": [
         "November's headline CPI was the softest of the last three months, but almost all of the decline came from one volatile line. The gasoline index fell 8.6%, and 11.3% before seasonal adjustment. Even after that drop, energy prices were still 13.9% higher than a year earlier, and gasoline 22.2% higher.",
         "Strip out food and energy and the picture barely moved. <b>Core rose 0.2%</b>, real progress from the 0.3% pace of the prior three months, but shelter (+0.4%) and food at home (+0.6%), the categories families feel most, kept climbing. Over 12 months, headline CPI is 3.7% and core 2.9%.",
         "That is why the Fed didn't wait for this report. On Dec. 9 the FOMC voted 12–0 to raise its range to 4%–4.25%, describing activity as expanding at a strong pace and inflation as elevated, even with November payrolls essentially flat. <b>A unanimous hike into stalled hiring shows which side of its mandate the committee is prioritizing.</b>",
       ],
       "chart": {"t": "What moved November CPI · monthly change, seasonally adjusted (BLS)",
                 "rows": [["Gasoline", -8.6], ["Energy", -4.6], ["All items", -0.1], ["Core (ex food & energy)", 0.2], ["Shelter", 0.4], ["Food", 0.5], ["Food at home", 0.6]]},
       "bottom": "Read the core number, not the headline. Clients will see \"prices fell\"; the trend the Fed is fighting hasn't turned yet."},
      {"kick": "Rates · deep dive", "h": "Treasuries rallied on the hike. Borrowers haven't felt it.",
       "tiles": [["2-yr", "4.78%", "−5 bp"], ["10-yr", "4.92%", "−9 bp"], ["30-yr", "5.31%", "−7 bp"], ["10y − 2y", "0.14 pt", "flatter"]],
       "p": [
         "Yields fell across the curve on decision day: the 2-year to 4.78% from 4.83%, the 10-year to 4.92% from 5.01% and the 30-year to 5.31% from 5.38%. The 10-year now sits just 0.14 point above the 2-year. A flatter curve typically reflects expectations that tighter policy now means slower growth later.",
         "Mortgage rates went the other way. Freddie Mac's 30-year fixed rate was 7.23% on Dec. 10, up from 7.21% a week earlier, so the drop in Treasury yields hasn't reached borrowers. <b>The bright spot for income clients:</b> a 10-year real yield of 2.81% means high-quality bonds are paying meaningful income above inflation.",
       ]},
      {"kick": "Liquidity · the angle the headlines miss", "h": "Policy tightened. Bank reserves rose anyway.",
       "p": [
         "Reserve balances climbed $86.9 billion in the week to $2.992 trillion on Dec. 9, as the Treasury drew its cash account down $95.2 billion to $867.5 billion. When the Treasury spends from that account, cash flows back into the banking system.",
         "That keeps funding markets comfortable even as the Fed raises its policy rate, <b>one reason credit conditions have stayed orderly</b> through this tightening cycle.",
       ]},
      {"kick": "Companies this week", "h": "Chip-design spending is strong. The mall is softer.",
       "p": [
         "Synopsys reported fiscal fourth-quarter revenue of $2.612 billion, up from $2.255 billion a year earlier, with a backlog of about $14 billion: corporate and chip-design spending remains firm.",
         "The household side looks different. Lululemon's third-quarter revenue fell 9% to $2.3 billion with comparable sales down 13%, and it plans to exit footwear in the first half of 2027. Synchrony's November net charge-off rate rose to 5.7% from 4.4%, though November had 30 charge-off cycle dates versus 25 in October, so the jump overstates the trend.",
       ],
       "quote": "Business spending is holding up better than household spending, and rate hikes press hardest on the household side."},
      {"kick": "Global", "h": "It isn't just the Fed",
       "p": [
         "The Bank of Canada raised its overnight target 25 bp to 2.75% on Dec. 9, citing less slack after upward growth revisions, with October inflation at 3.1%. At the ECB, board member Philip Lane said a December increase would bring cumulative hikes this year to 0.75 point. <b>Synchronized tightening abroad means U.S. rates aren't moving in isolation.</b>",
       ]},
    ],
    "book_title": "What it means for client portfolios",
    "book": [
      ["Cash & T-bills", "Pay more after the hike. The 2-year at 4.78% sits above 3.7% headline inflation.", "Tailwind"],
      ["Bond ladders", "Yields eased on decision day; maturing rungs still reinvest near 5% on the long end.", "Steady"],
      ["Variable-rate debt", "HELOCs and other floating-rate loans reset higher after a quarter-point hike.", "Watch"],
      ["Mortgages & refis", "The 30-year is at 7.23% and edging up. Treasury relief hasn't reached borrowers.", "Watch"],
      ["Household budgets", "Gas relief is real, but groceries (+0.6%) and shelter (+0.4%) are still climbing.", "Mixed"],
    ],
    "qa": [
      {"q": "Did the Fed just raise interest rates?", "a": "Yes, by a quarter point.", "b": "The FOMC voted 12–0 on Dec. 9 to lift its range to 4%–4.25% and said inflation remains elevated. If you carry variable-rate debt, it's worth checking your payment. The flip side: cash and short-term Treasuries now pay more.", "n": "Fed funds target 4%–4.25% (Federal Reserve, Dec. 9)."},
      {"q": "Is inflation coming down?", "a": "Not on the yearly measure, but core is cooling.", "b": "Prices dipped 0.1% in November because gasoline fell 8.6%, but they're still 3.7% higher than a year ago. Core inflation slowed from 0.3% a month to 0.2%, and that gradual cooling is the trend that matters.", "n": "CPI −0.1% m/m, 3.7% y/y; core +0.2%, 2.9% y/y (BLS)."},
      {"q": "Are mortgage rates falling?", "a": "Not yet.", "b": "Freddie Mac's 30-year rate was 7.23% on Dec. 10, even as the 10-year Treasury eased to 4.92%. Mortgage rates move on more than one input, so comparing offers from several lenders does more than waiting for the perfect week.", "n": "30-yr fixed 7.23% (Freddie Mac via FRED, Dec. 10)."},
      {"q": "Should I keep more in cash?", "a": "For near-term needs, cash is paying well.", "b": "Short-term Treasury yields near 4.8% now sit above headline inflation of 3.7%. For longer-term money, a mix of maturities keeps income steady whichever way rates go next.", "n": "2-yr Treasury 4.78% (FRED, Dec. 9); CPI 3.7% y/y (BLS)."},
    ],
    "table_title": "Next up",
    "table": [
      ["Jan. 13, 2027", "December CPI", "8:30 a.m. ET (BLS)"],
      ["Jan. 26–27, 2027", "FOMC meeting", "Next Fed decision"],
      ["Jan. 27, 2027", "Bank of Canada", "Next rate announcement"],
    ],
  },
}

def preview_html(ed="pm", label="Preview of a sample briefing"):
    s = SAMPLE[ed]
    q = s["qa"][1] if ed == "pm" else s["qa"][0]
    stats = s["stats"][:3]
    lead = s["deep"][0]
    st = "".join(f'<div class="aip-st"><span>{E(x["k"])}</span><b>{E(x["v"])}</b><i class="{x["d"]}">{E(x["c"])}</i></div>' for x in stats)
    return f'''<div class="ai-preview ready" aria-label="{E(label)}">
        <div class="aip-head"><div class="aip-brand"><img src="/logo-192.png" alt="" width="28" height="28"><span class="w">Alpha<span>Gen</span></span></div><div class="aip-ed"><b>{E(s["edition"])}</b><span>{E(SAMPLE["date"])}</span></div></div>
        <div class="aip-one"><span class="aip-k">Today in one line</span><p>{E(s["oneline"])}</p></div>
        <div class="aip-stats">{st}</div>
        <div class="aip-one"><span class="aip-k">{E(lead["kick"])}</span><p><b>{E(lead["h"])}.</b> Gasoline did the work; core and shelter kept rising.</p></div>
        <div class="aip-qa"><span class="aip-k">Client talking point</span><b>“{E(q["q"])}”</b><p><strong>{E(q["a"])}</strong> {E(q["b"])}</p><small><span>Cite</span>{E(q["n"])}</small></div>
        <a class="aip-foot" href="/institutional#sample">Sample edition · {E(SAMPLE["date"])} · <b>Read the full briefing →</b></a>
      </div>'''

def sample_json():
    return json.dumps(SAMPLE, ensure_ascii=False).replace("</", "<\\/")
