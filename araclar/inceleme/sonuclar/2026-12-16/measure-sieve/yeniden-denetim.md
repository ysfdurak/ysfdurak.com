# Re-check: Measure Sieve (fixed build, http://localhost:8102/)
Scripts a*.py b*.py r1–r5.py, outputs *.txt, downloads dl/, pictures shots/. Chromium, EN unless noted. Excel, Tabular Editor and Power BI Desktop were not available.

## Severity 3 (all 14 rerun)
| ID | Result | Seen |
|---|---|---|
| M1 | gone | Scenario, Customer List, Slicer Helper, Days, u Table ref only, Visits, Channels now say "Used in: …"; if ticked by hand: "would break …", no copy offered, script prints "// Skipped". |
| M2 | gone | Product, Subcategory, Account, Account Customer Bridge: "Carries the filter between …"; no candidates; script skips Product. |
| M3 | gone | (a) Satış İadesi / Iskonto Oranı used, copy 13 → 12 keeps both. (b) u indirim oranı / u İSKONTO used and kept in the TMDL copy. |
| M4 | gone | Fallback and u noselection: "In calculation group …"; kept in copy. |
| M5 | gone | Fiscal Year / Month / Month Name: "Used in: YTD Fiscal · calendar"; not removed even if ticked. |
| M6 | gone | Old Targets: "Source query in Power Query for: Merged. Turn off load instead of deleting."; script skips it. |
| M7 | gone | Cust Key, Segment Code, Old Targets[Year]: "Used in Power Query"; step has only City and Load Stamp, and no step at all when only Year is ticked. |
| M8 | gone | Dangling, HR, 04, 05 and 03: no column permission, perspective or translation entry left for a removed item; OLS columns are kept; new check line shown. |
| M10 | partly | All secrets of the three original files are *** on screen, .md and .html; warning text mentions passwords. Other secrets still leave in clear, see N1 and N2. |
| M11 | gone | Bucket Key, Metric Fields, u groupby, u Alanlar used. |
| M12 | gone | u mobil renk no longer unused; kept. |
| M13 | gone | u Range Key, u DynParam, u Base Brand (both alternateOf spellings), Modified At used and not in the Power Query step. |
| M43 | gone | Cell is quoted; excel-tab parse returns `"Region: " & SELECTEDVALUE(Store[Region], "All")`. |
| M44 | gone | Line break kept inside a quoted cell. |

## Severity 2 sample (38 rerun)
| ID | Result | Seen |
|---|---|---|
| M9 | gone | model + thin report: "Verification passed", 31 → 29; second pair passes too. |
| M14 | gone | Subcategory: Check, "Level of a hierarchy used in a visual: Prod H". |
| M15 | gone | "No new broken references (already in the original: …)"; Pages and Things to watch name the missing fields. |
| M16 | gone | Broken One / Broken: warning in Clean up, in explanations and in Things to watch. |
| M17 | gone | "6 removed and verified, 9 left for you to do". |
| M18 | gone | Dangling: verification passes, Sales[D] stays. |
| M19 | not reachable | No sample fails verification any more, so the failed state could not be seen. |
| M20 | gone | 598 squares, proportional: 270 unused / 106 chained / 90 indirect / 132 used. |
| M21 | gone | Both Used: "hidden page opened by a button", "tooltip page". |
| M22 | gone | No same-formula group for S1/S2, GDP/GDP2, Spaced A/B. |
| M23 | gone | "same formula but different formatting … one cannot replace the other". |
| M24 | gone | Report and script both say "remove it from the table's DAX formula". |
| M26 | gone | Newest model is selected. |
| M27 | gone | No "without their folders" warning. |
| M28 | gone | "Indirect use · through Gross Profit (Overview)"; status per measure in .md. |
| M29 | gone | Margin Calc, NAMEOF, YTD and column lists are in .md. |
| M30 | gone | "OLS: Sales[RowGUID]: hidden from the role". |
| M31 | gone | Chain: Scenario (calculated), 0 sources. |
| M32 | gone | cust.xlsx feeds Orders, Customers; Rev has 2 sources. |
| M33 | gone | srv-9.firma.local, parameter: Sunucu. |
| M34 | gone | legacysrv feeds Legacy. |
| M35 | gone | DirectLakeT listed under its source. |
| M36 | gone | "Fabric Warehouse … S Fabric". |
| M37 | gone | "Web / API", with the relative path. |
| M38 | gone | RangeStart = 2024-01-01 00:00:00. |
| M39 | gone | Relationship list shown. |
| M40 | gone | Model selector visible in Document. |
| M45 | gone | Sales 16/25, Product 3/5, Store 2/3. |
| M46 | gone | SATIŞ and İADESİ find the same rows as lower case. |
| M47 | gone | scrollWidth 390 at 390 px, 320 at 320 px. |
| M52 | gone | Ghost card listed with its missing field; "+2 text boxes…". |
| M54 | gone | Unreadable PBIX is its own entry, not tied to 10_buyuk. |
| M62, M64, M71–M73, M78 | gone | KPI target and status / format formula shown; diagram lines separate and dashed; no hidden selection; clear messages; map is no longer a tab stop per square. |

## Regression checks
- Unused items still found: every item the fixtures mark as unused (prefix x) is still Looks unused / Chained, except ones with a real tie (relationship key, OLS, the last columns of a table used as a whole). No item marked used is called unused. Own file R1.pbit: 16 of 16 dead measures (named only in comments or strings, cycles, chains, same name as a column) and 4 of 4 dead tables found.
- Copies hold together: all 14 .pbit files that give a copy were rebuilt with everything selected and scanned independently: 0 new dangling references, other parts byte-identical (only DiagramLayout loses deleted tables). Both PBIP copies compared line by line: fine.

## New problems
**N1 · severity 3 (same scale as M10): keys in parameters and URLs with other names are written in clear.**
File V2/R3.pbit (made by r3.py; parameters plus web queries). Load, Document > Sources, Download Markdown / printable HTML.
Visible: `AppKey = 9f8a7c6b…` and `SubscriptionKey = 0123456789abcdef…` (32 hex characters each), `EncryptionKey`, `Anahtar`, and a Slack webhook URL. From R1.pbit/R2.pbit also a webhook URL used directly as a source, `?anahtar=…`, and parameters named PrivateKey, SharedKey, HmacKey, AuthKey, FunctionKey, MapsKey (with short neutral test values).
Masked correctly: ApiKey, Token, Parola, Şifre, db_pass, Credential, sk-…, ghp_…, AKIA…, JWT, sig=, code=, access_token=, user:password@host, AccountKey, pwd={…}.
The page says "Values that look like passwords or keys are hidden as ***".
On screen only (M code view): `Query=[appid="…", code="…"]` is not masked.

**N2 · severity 2: secrets inside DAX, RLS filters and descriptions are exported in clear.**
Same files: measure `"https://x.com?api_key=MEASVAL"`, calculated column `"token=CALCVAL"`, role filter `"apikey=ROLEVAL"`, measure description `DB password: …` all appear in .md (R1 also in .html); measure and calculated column also in "Copy full result for Excel".

**N3 · severity 1: a VAR with the same name as a table counts as use of the table** (R1.pbit: table zzVarTbl "Used in: …" for `VAR zzVarTbl = …`). Errs on the safe side.
