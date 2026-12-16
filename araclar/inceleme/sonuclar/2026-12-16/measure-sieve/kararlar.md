# Verdicts: Measure Sieve

Fresh context per candidate; scripts a*.py, b*.py; screenshots in shots/. Crafted inputs were opened and checked; all were fair for their claims unless noted.

| ID | Verdict | Severity | Corrected claim (if Partly) / note | Evidence |
|---|---|---|---|---|
| M1 | Reproduced | 3 |  | V1: Scenario, Customer List, Slicer Helper: "None of its columns or measures are used", "Nothing breaks in the files you loaded.", "Verification passed", Tables 6 → 3 (all three ticked; Calc Bridge 5 → 4). Copy keeps Selected Scenarios / Top N Sales / Is Filtered / Day Count without the tables. Script: Model.Tables["u Table ref only"].Delete(); while v13 rowcount is used. Visits and Channels also unused. Input is fair. |
| M2 | Reproduced | 3 | The panel does print "'Product' is used in a relationship" (same for the other three), but still preselects them and the script deletes them. | V2: "6 of 9 tables look unused."; script deletes Account Customer Bridge, Account, Product, Subcategory (plus Channels, Visits). A bridge one hop between two used tables (Calc Bridge) is recognised as "Indirect use". |
| M3 | Reproduced | 3 |  | V3: (a) Measures 13 → 10, passed; copy has V İ/i=[satış iadesi], V I/ı=[ıskonto oranı] without targets. (b) culture tr-TR; 'v büyük' = [U İNDİRİM ORANI] + [u iskonto] stays, both targets gone, "✓ No broken references". Fair for a tr-TR model; the engine's own name matching could not be run here. |
| M4 | Reproduced | 3 |  | V4: Fallback preselected, gone from copy; multipleOrEmptySelectionExpression still "[Fallback]"; passed. "u noselection" also "Not found in visuals, filters or formulas". |
| M5 | Reproduced | 3 |  | V5: Only the 3 columns ticked: "Nothing breaks", Columns 15 → 12, passed; calendarColumnGroups still names Fiscal Year, Fiscal Month, Fiscal Month Name. |
| M6 | Reproduced | 3 |  | V6: "Nothing breaks in the files you loaded." + Model.Tables["Old Targets"].Delete(); Merged M: Source = #"Old Targets". |
| M7 | Reproduced | 3 |  | V7: "// Customers = Table.RemoveColumns(#"Previous step", {"City", "Cust Key", "Segment Code"})" + "Nothing breaks"; Orders M joins on Cust Key and expands Segment Code. Old Targets {"Year"} likewise. |
| M8 | Reproduced | 3 |  | V8: Four cases run, all "Verification passed": columnPermissions Secret Calc / Secret Margin / 'x ols hesap' remain; perspective hierarchy Band H remains; culture entries Band, Old M, Old Draft, 'It''s unused' remain. 03_butunluk: level Y and table "x ct orphan" translations remain too (there the verification fails for the reason in M18). Effect in Power BI Desktop not tested. |
| M9 | Reproduced | 2 |  | V9: 02_model.bim + thin report: "✗ No other item was lost: Sales[Rapor Ölçüsü]", "✗ Every used item is still used: Sales[u cat], ... and 29 more"; only 3 unused measures were selected. Second pair: only the Rapor Ölçüsü line fails. |
| M10 | Reproduced | 3 |  | V10: On Sources, in the .md and in the .html: pwd=Gizli123, password=Parola9, apikey=SECRET123KEY, ApiKey = SUPERSECRET, pwd=Secret99, api_key=ABC123TOKEN, Password=Passw0rd!, sk-live-SECRET123. Warning text names only server names and file paths. (Severity by judgement: secrets leave in a file meant to be shared.) |
| M11 | Reproduced | 3 |  | V11: (a) only Bucket Key ticked: "Nothing breaks", passed, 15 → 14, groupByColumns still Bucket Key. (b) Metric Picker[Metric Fields] unused and in the list. (c) u groupby, u Alanlar unused. |
| M12 | Reproduced | 3 |  | V12: "Nothing breaks", Measures 37 → 36, passed; mobile.json still has "Property": "u mobil renk". |
| M13 | Reproduced | 3 |  | V13: Three columns unused, "Nothing breaks", all in the Power Query step; tables ParamList and Detail unused; Orders Traps step has "Modified At". Also re-tested with alternateOf written as baseColumn {table, column}: same result. |
| M14 | Reproduced | 2 |  | V14: Expanded row says only "Column loaded from the data source (no formula)"; no mention of Prod H. (The visual shows only level Cat.) |
| M15 | Reproduced | 2 |  | V15: All three cases passed with both ticks. (a) the Clean up page does say "2 field(s) ... missing: Deleted Measure, Nope[Col]"; Document > Pages and Things to watch on screen say nothing. |
| M16 | Reproduced | 2 |  | V16: Broken One / Broken: status Used, plain explanation, no warning in row, explanations or "Things to watch". |
| M17 | Reproduced | 2 |  | V17: 01: 63 → 55, 47 → 47, 10 → 10, "Not removed automatically (17)" beside the tick and "Verification passed". Retail: 28 selected, (20) not removed. |
| M18 | Reproduced | 2 |  | V18: "✗ Every used item is still used: Sales[D]"; downloaded copy has Sales columns Amt, D. 03: Sales[x calc rel], same. |
| M19 | Reproduced | 2 |  | V19: Failed result followed by "Download Dangling.clean.pbit" (class "btn primary") and the same "Next:" text. |
| M20 | Partly | 2 | The map draws only the first 600 of 2,400 measures without saying so, so the map alone looks fully unused; the headline ("1507 of 2400 measures look unused") and the chips are right. | V20: 600 cells, all data-s=unused; chips 2400 / 1083 / 424 / 362 / 531. |
| M21 | Reproduced | 2 |  | V21: Both rows: "Check · Only on a hidden page: Nav / VT"; expanded rows add no hint. |
| M22 | Reproduced | 2 |  | V22: "2 group(s)...: S1 = S2 · GDP = GDP2", "Keep one and point the others to it"; md: "Spaced A = Spaced B". |
| M23 | Reproduced | 2 |  | V23: "Sales KPI = Sales Dynamic Fmt = With Detail Rows" + keep-one advice; in the file they differ in kpi, formatStringDefinition, detailRowsDefinition. |
| M24 | Reproduced | 2 |  | V24: Script "Skipped (column of a calculated table; remove it from the table's DAX formula)" vs report "data column; remove it in Power Query", both files. |
| M25 | Reproduced | 1 |  | V25: Script deletes "x ct orphan", then "x ct orphan2" (= 'x ct orphan') under "Order matters". End result of running the whole script is the same. |
| M26 | Reproduced | 2 |  | V26: Counters 7 / 15 / 6, dropdown still 04_sahte_gecti. |
| M27 | Reproduced | 2 |  | V27: Both pairs: warning and "Based on the 1 report(s)" (4 pages, 12 visuals / 1 pages, 15 visuals) together. |
| M28 | Reproduced | 2 |  | V28: Total Cost and Sales LY: "Indirect use" beside "Used in: Not used in any visual"; md same phrase as Test Measure, no status. |
| M29 | Reproduced | 2 |  | V29: No match for Margin Calc, NAMEOF or YTD; row "Sales / 16 / 37"; no column list. |
| M30 | Reproduced | 2 |  | V30: Section 6 lists only "Managers › Customer"; RowGUID not in the file. |
| M31 | Reproduced | 2 |  | V31: "comes from 1 sources": srv-01 > Sales > Sales; Scenario absent. |
| M32 | Reproduced | 2 |  | V32: cust.xlsx feeds "Customers" only; Rev lineage: "SOURCE 1 sql-erp". |
| M33 | Reproduced | 2 |  | V33: ".firma.local, database: DWH, Param" on Sources; checklist "Access to SQL Server: .firma.local". |
| M34 | Reproduced | 2 |  | V34: Legacy only in the tables list and "Unrelated table"; legacysrv nowhere. |
| M35 | Reproduced | 2 |  | V35: Fabric row has an empty "Feeds tables"; DirectLakeT not on the tab. |
| M36 | Reproduced | 2 |  | V36: "S Fabric · Generated in Power Query; no external source" (Lakehouse and SapHana are shown as "Unrecognised connector"). |
| M37 | Reproduced | 2 |  | V37: "File https://api.firma.com"; "File https://api.example.com" without v1/x. |
| M38 | Reproduced | 2 |  | V38: "RangeStart = (no value; possibly a template file)", also RangeEnd. |
| M39 | Reproduced | 2 |  | V39: "60 tables; showing a list instead of a diagram." then only the table list; file has 59 relationships. |
| M40 | Reproduced | 2 |  | V40: #modelSelect visible in Clean up, hidden in Document; only the two file chips are named, not which one is shown. |
| M41 | Reproduced | 1 |  | V41: Return Reasons: "Could not be explained automatically"; Distinct Segs explained; Retail measure Returns also unexplained. |
| M42 | Reproduced | 1 |  | V42: Screen and md: Salary Detail, then HR Overview; pageOrder ["p1","p2"], p1 = HR Overview. |
| M43 | Reproduced | 3 |  | V43: Clipboard cell is unquoted raw text; excel-tab parse gives `Region:  & SELECTEDVALUE(Store[Region], "All")`. Excel itself not available. |
| M44 | Reproduced | 3 |  | V44: `// left over from the 2023 budget work [Total Sales] - [Old Target]` on one line. |
| M45 | Reproduced | 2 |  | V45: Tables 13/25, 2/5, 1/3, Calendar 4/5; recount from the other tabs 16, 3, 2, 4. |
| M46 | Reproduced | 2 |  | V46: SATIŞ → only V tablo; satış → all 13. İADESİ → nothing. |
| M47 | Reproduced | 2 |  | V47: 390 px: scrollWidth 632, PRE.dax right edge 632. 320 px sample: scrollWidth 351. Sample at 390 px is fine. |
| M48 | Reproduced | 1 |  | V48: activeElement = BODY in all cases. Mitigation: the next Tab lands back on the chip. |
| M49 | Reproduced | 1 | Ticking Raw does warn "Removing 'Raw' breaks Bridge[AcctKey], Bridge[CustKey]" and the script skips it, so no damage. | V49: Columns "Used in: Bridge[AcctKey], Bridge[CustKey]"; table "None of its columns or measures are used · Looks unused". |
| M50 | Reproduced | 1 |  | V50: "Virtual Dead / Used in: Virtual Col". Errs on the safe side. |
| M51 | Reproduced | 1 |  | V51: EN and TR texts exactly as quoted, for a COUNT on Sales[Code]. |
| M52 | Reproduced | 2 |  | V52: "+3 text boxes, images or shapes"; file has one textbox, one shape, Ghost card; Pages does not list it. |
| M53 | Reproduced | 1 |  | V53: Last of 37 rows ends at y=3427, notice at y=3460; names the field only. |
| M54 | Reproduced | 2 |  | V54: "Based on the 2 report(s)", "bozuk_model assumed to use the 10_buyuk model"; the page also says its model could not be read. |
| M55 | Reproduced | 1 |  | V55: md summary 36, table row 37, Clean up tab 37. |
| M56 | Reproduced | 1 |  | V56: Tables 24 vs 25 in file; no "LocalDateTable" on the Clean up page; md has the relationship but no such table row. |
| M57 | Reproduced | 1 |  | V57: Rows srv-01 (DW) and SRV-01 (no database), "16 data sources". |
| M58 | Reproduced | 2 |  | V58: "S Concat · From parameters: Env". |
| M59 | Reproduced | 1 |  | V59: "POWER QUERY 1 · Orders-p". |
| M60 | Reproduced | 1 |  | V60: "DQ · M code" twice. |
| M61 | Reproduced | 1 |  | V61: "- [ ] Access to Entered data: (location not in the file) (which account connects): ______". |
| M62 | Reproduced | 2 |  | V62: "The [Active Headcount] measure." / "The [Avg Salary] measure." |
| M63 | Reproduced | 1 |  | V63: "One of 3 results depending on conditions."; "30 of 35 measures explained". |
| M64 | Reproduced | 2 |  | V64: shots/m64.png: Api–Folder–Native in one row, both lines overlap behind Folder; no dashed line visible. |
| M65 | Partly | 1 | The diagram is cut off at the right edge (Customer at 1366 px, Sales at 390 px) and "Account Customer Brid…" is shortened, but the box scrolls; where the browser shows classic scrollbars a scrollbar is visible. Only with hidden or overlay scrollbars is there no sign. | V65: shots/m65.png, m65b.png; scrollWidth 1240 in 1126; 740 in 356; overflow-x auto. |
| M66 | Reproduced | 1 |  | V66: 18 such lines in 07; "Unrelated table: Sales" in the one-table model; Old Targets in the sample. |
| M67 | Reproduced | 1 |  | V67: Chips are plain <span class="source"> without a button. |
| M68 | Reproduced | 1 |  | V68: Dropdown 02_rapor_kenar twice, two equal chips. |
| M69 | Reproduced | 1 |  | V69: Sample lineage "Product Table", no dialog, only chip "Sample: Sales Report.pbit (sample data)". |
| M70 | Reproduced | 2 |  | V70: Cleanup list empty, 0 ticks left on Columns and Tables. |
| M71 | Reproduced | 2 |  | V71: "No items match this filter." with "9 item(s) selected." |
| M72 | Reproduced | 2 |  | V72: Together: "No report found", 02_report.json not mentioned; alone: "No report or model found in 02_report.json". |
| M73 | Reproduced | 2 |  | V73: Exact text as quoted; the page falls back to the sample. |
| M74 | Reproduced | 1 |  | V74: Exact text as quoted; counters 0 / 0 / 0. |
| M75 | Reproduced | 1 |  | V75: "(unknownCompression)" shown. |
| M76 | Reproduced | 1 |  | V76: Downloads "Sales Report-handover.html"; no new tab, no print() call; message "Downloaded: ...". |
| M77 | Reproduced | 1 |  | V77: Heading at y=2914 of 4733 (sample), 16815 (10_buyuk), 17065 (Big). |
| M78 | Partly | 2 | The map adds one tab stop per square, so up to 600 (not one per measure: 2,400), before the search box; same-formula links add more. | V78: Big.pbit: 703 focusable elements before #search; sample: 16 squares. |
| M79 | Reproduced | 1 |  | V79: ArrowRight: focus stays on Measures; 3 tablists, 10 tabs, no aria-controls, all tabindex 0, 0 tabpanels. |
| M80 | Reproduced | 1 |  | V80: #docmode and section.verdict both aria-live="polite". Screen reader output itself not tested. |
| M81 | Reproduced | 1 |  | V81: input[data-sel] 16×16 with no <label>; .jump in the formula 20 px high (101×20, 94×20). |
| M82 | Reproduced | 1 |  | V82: <html lang="en">, <nav class="bar" aria-label="Bağlantılar">. |
| M83 | Reproduced | 1 |  | V83: All six strings seen (the lineage one with start "Main › Rev (card)"). |
| M84 | Reproduced | 1 |  | V84: "Satis Raporu-devir-belgesi.md". Read from the browser's suggested name. |
| M85 | Reproduced | 1 |  | V85: "Test Measure / Satış" in the Turkish list. |

## Seen while verifying (not counted)
- M46: in Turkish, İADESİ finds nothing and "iadesi" finds only V İ/i, not "Satış İadesi".
- M48: the next Tab returns to the chip, so the practical harm is mainly for screen reader users.
- M43: the cell is written raw; any formula starting with a double quote is affected.

85 candidates · 82 reproduced · 3 partly · 0 not reproduced · 0 not testable
