# Verification — news-image-20261205 ("SATURDAY, ON THE FAULT LINE")

## Render
- `entry.png`: 1024×1024, 232,437 bytes (≤1 MiB).
- sha256: `1e72ed8fa97d8a82f9367908cbf2b4fe5bac97d67b989fded6da3170834d088f`
- Headline fix 2026-12-06: L1 lead headline changed from "SIEGE ENDS AT REKO DIQ — 8 HOSTAGES EXECUTED, 16 DEAD" to "SIEGE ENDS AT REKO DIQ — 8 HOSTAGES EXECUTED" — the 16 total was confirmed 6 Dec, not 5 Dec, and must not be headlined; the body still says "The final toll, 16 dead, is confirmed on Sunday." New sha256 re-verified below (two fresh renders byte-identical, no-Pillow and grader-like checks re-run, all matching).
- Determinism: rendered 3× via `main.py` (two fresh `MAKEFUN_OUTPUT_DIR`
  runs + the bundled copy) — all three byte-identical.
- Direct `render()` call tested once during the build (no exception swallowed
  by the fallback, correction 118).

## Text-measurement fit check (`/tmp/fit_check_20261205.py`, 169 checks, 0 failures)
- Masthead date (803 px), spec line (513 px), subhead (608 px) all ≤ 992 px;
  subhead names 5 stories.
- Numbers band: all 6 figures ≤ 155 px at 26 px; both label lines ≤ 159 px.
- Region chips: single line 960 px at 11 px (≤ 992); chips sum to 38; 10 regions.
- Leads: headlines ≤ 2 lines, bodies ≤ 5 lines, WHY IT MATTERS 1 line each;
  worst vertical 111.0 px ≤ 112 px row height.
- Small cards: headlines ≤ 2 lines, summaries ≤ 2 lines, sources ≤ 192 px;
  worst vertical 91 px ≤ 93 px row height.
- Register: every whole line (number + chip + headline + source) fits its
  484 px column at 9 px (worst 269 px used of 373 px available).
- Timeline: all 6 label boxes inside margins, no two labels overlap.
- DATE CHECK: 3 lines at 11 px, box height 52 px (fits its 52 px zone).
- Footer sources: 3 lines at 8 px.
- `news.json` carries all 38 pool ids P01–P38, each exactly once.

## Map pin spacing (numeric, min centre distance ≥ 17 px — correction 86)
World map (332×270 frame): min 20.0 px (Kyiv–Stuttgart). All other world pairs
43.4–217.8 px. USA DETAIL dot and GULF DETAIL dot ≥ 43 px from every pin.
USA inset (150×74): min 27.8 px (Vandenberg–San Francisco display positions).
GULF inset (150×74): min 42.1 px (Doha–Hormuz). All ≥ 17 px.
USA leader lines: every leader segment clears every other display pin by
≥ 9.6 px (min 9.6 px, San Bernardino leader vs Vandenberg pin); no leader
crosses a pin face; no true-location dots (correction 73).
Checked visually at 3× zoom: all 13 pins on land / in the right sea
(Kyiv + Stuttgart on Europe, Xichang on Asia, Semeru on Java, Doha on the
Qatar coast, Hormuz in the strait, Reko Diq on the Pakistan coast, all six
USA pins on US land with leaders to their true spots).

## Sandbox tests (corrections 65/104, synthesis principle 14)
1. Normal render: `MAKEFUN_OUTPUT_DIR=/tmp/outA python3 main.py` and
   `/tmp/outB` — both exit 0, byte-identical to the bundled `entry.png`.
2. No-Pillow path: copy of the entry dir, `python3 -S main.py`
   (site-packages off, so `import PIL` fails) with `MAKEFUN_OUTPUT_DIR` set
   — exit 0, output byte-identical to the bundled `entry.png` (fallback copy).
3. Grader-like: read-only copy of the entry dir (`chmod -R a-w`), cwd `/`,
   user `nobody`, `python3 -P -s main.py`, `MAKEFUN_OUTPUT_DIR` set —
   exit 0, output byte-identical to the bundled `entry.png`; the read-only
   repo gained no files (OUTPUT-only writes).
- Fonts: DejaVu only (`DejaVuSans`, `DejaVuSans-Bold`, `DejaVuSerif-Bold`),
  every load falls back to `ImageFont.load_default()`; no Noto, no oblique
  variant (no `DejaVuSans-Oblique` on this image — correction 117).

## Visual checks (2× zoom, all zones; 3× map)
- Masthead: date dominant, concept title red, spec strip, 5-story subhead.
- Numbers band directly under the masthead; first figure is a toll (8).
- Fault line: drawn jagged crack full-width between the numbers band and the
  story zone, red glow at the widest break, no text label. (Fixed during
  review: first crack amplitude reached into the numbers-band label line;
  amplitude reduced so the crack stays inside its 14 px band.)
- Timeline: 6 exact times, 02:38–21:19, one register story per marker, labels
  clear of the edges, dx offsets with no overlaps.
- Leads: 3 drawn scenes (mine, Kyiv dam, Fort Hood gate), headlines carry the
  hard number + consequence, WHY IT MATTERS under each.
- Small cards: all 10 art areas are scenes filling the frame at card height
  (Bitcoin = bold plotted chart inside a trading-floor scene, never a lone
  coin; no strips/flags/flat icons — hard gate, correction 168).
- Map: compact block, legend in 2 columns under the map, USA + GULF insets
  inside the frame. (Fixed during review: GULF DETAIL label overlapped pin 7;
  moved below its dot. GULF inset border was painted over by a duplicate
  rectangle; duplicate removed.)
- Register: numbered list, 2 columns, one line per story, sources right-aligned.
- DATE CHECK: opens with the affirmative claim, 3 lines at 11 px, red border.
- Footer: every cited source expanded to its full name + tag legend.

## Full exclusion list (wrong-day items — pool.md "Excluded")
- Fujian Jikeng Tunnel truck fire, 26 killed — 4 Dec 15:50 UTC (toll of 26
  confirmed 5 Dec; occurrence 4 Dec)
- Migrant boat sinks off Tunisia, 23 dead — 4 Dec
- US F-16 goes down near Strait of Hormuz — 4 Dec (5 Dec follow-ups: friendly-fire
  theory, Iran's claim)
- Sarov nuclear-weapons centre blast, 5 killed — 3 Dec evening
- Ralph Siegel dies, 81 — 4 Dec ~16:00 UTC
- John Bolton sentenced to 6 months — 4 Dec
- Israeli strike on Gaza's Nasser Hospital, 6 killed — overnight 1–2 Dec
- FAA nationwide ground stop — 13 Nov
- Binance $6.3bn heist — 29 Oct
- Kryvyi Rih double-tap strike — 20 Nov
- Nvidia −7.81%, 10-Q delay, ~$330bn wiped — 4 Dec close
- TSMC 5th Arizona fab, $365bn claim — 4 Dec
- US jobs report: −6,000 payrolls — 4 Dec (BLS release)
- RBI repo rate hike 50bp to 6.00% — 4 Dec
- OECD Economic Outlook, global growth 3.2% — 4 Dec
- EU 1.79bn euro Ukraine disbursement — 4 Dec
- Copernicus: November first month above 2°C (2.05°C) — data 2 Dec, reported 3 Dec
- Europa Clipper Earth flyby — 3 Dec
- HCMC eatery gas explosion, 6 injured — 4 Dec ~18:30 UTC (first reports 5 Dec UTC)
- Canada beats Jamaica 3-1, Concacaf W Championship final — finished ~01:15 UTC 6 Dec
- Trump pardons Billie Holiday + 59 others — 4 Dec (DOJ list)
- Cuba leaflet-dropping plane over Havana — 4 Dec 15:55 UTC
- Fake Macron-Burnham call row — 4 Dec (joint UK-France statement)
- Lagarde to chair World Economic Forum — 4 Dec (WEF board vote)
- EU critical-minerals draft — 4 Dec
- Critics Choice nominations — 4 Dec
- Mercosur summit — 4 Dec
- Spain snap election — 6 Dec (not 5 Dec)
- Surfer dies in shark attack, eastern Australia — 6 Dec ~01:28–03:04 UTC

## Notes / judgment calls
- Africa is 2 because the Women's World Cup playoffs (Ghana, South Africa)
  count under Africa — played in Morocco by African teams.
- P10 Tianwen-2 pin is Xichang (launch site); the sampling happened in deep
  space — the card says so ("First asteroid samples taken; due back on Earth
  late 2027").
- P36 register line states the October date inside the headline ("China tested
  space weapon in Oct").
- P14 register line does not call Sydney's 40°C a 5 Dec record (it was Friday);
  the story is the continuing heatwave.
- P30 register line says the ceasefire "takes effect" (proposed 30 Nov).
- P01 lead: "8 hostages executed" is the 5 Dec figure; the 16 total is shown
  only as "confirmed on Sunday" in the body, never headlined as a 5 Dec toll.
- P08 card: the IRGC five-tanker claim is labelled CLAIM and the summary says
  the claim is unverified; the verified UKMTO hit is the fact.
- P06 card: the 600,000+ toll is attributed to MI6 in the headline and summary.
- P04 card: Binance $40,833 / 13:09 UTC only; $42,000 and the Coinbase overnight
  figure are not used anywhere.
- Sources kept as reported with no invented fuller form (PVMBG, UKMTO, IRGC,
  dpa, Farside, PMO Singapore); full names are in the footer.
- No computed day-counts in any scene (correction 87): the only numbers drawn
  in scenes are the Bitcoin chart's plotted $126,200 → $40,833 from the data.
- Region tally was counted story by story from the data (correction 24):
  NA 9 (P11, P12, P13, P22, P23, P24, P34, P35, P38), Europe 9 (P03, P06, P15,
  P16, P17, P30, P31, P32, P33), Middle East 4 (P07, P08, P09, P19),
  East Asia 2 (P10, P36), SE Asia 3 (P02, P25, P26), South Asia 2 (P01, P20),
  Africa 2 (P27, P28), Latin America 2 (P21, P29), Oceania 2 (P14, P18),
  Global 3 (P04, P05, P37) = 38.

## Kit check
NOT run (top-level runs it after bundling). No bundle, repo creation, upload,
or submission was done by this build.
