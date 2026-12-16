# Candidates (merged): Measure Sieve (http://localhost:8102/)

"load" = "Choose file" (or set_input_files on #fileInput). "sample" = the data shown when the page opens. "Build" = "Build and verify the copy".

### M1 · Blocker
Claim: A table that a used measure references only as a whole table (COUNTROWS('Scenario'), TOPN(5,'Customer List'), ISFILTERED('Slicer Helper'), ALL(Channels)) is reported as unused. The panel says nothing breaks, the Tabular Editor script deletes the table, the cleaned copy really loses it when it is a calculated table, and the app still says "Verification passed".
Repro: http://localhost:8102/?lang=en · 1280x900 · load <calisma>/measure/P/fx/04_sahte_gecti.pbit. 1) Clear selection. 2) Tables tab: tick Scenario (also Customer List, Slicer Helper). 3) "Build and verify the copy". 4) Download, unzip, read DataModelSchema (UTF-16LE JSON). Script path: load <calisma>/measure/P/fx/01_dax_kenar.pbit, Clear selection, Tables tab: tick "u Table ref only", "Copy Tabular Editor script". Second file: <calisma>/measure/F/in/Calc Bridge.pbit, Tables tab, tick only Days, build, download; <calisma>/measure/F/in/Snowflake Bridge.pbit, Tables tab, rows Visits and Channels.
Look for: "None of its columns or measures are used" / "Looks unused" on the table; "Nothing breaks in the files you loaded."; "Verification passed", "✓ No broken references in the remaining formulas", "Tables 6 → 5" (Calc Bridge: "Tables 5 → 4"). In the copy, measure Selected Scenarios = COUNTROWS('Scenario') (Calc Bridge: Day Count = COUNTROWS(Days), "Used · 1 visual field") remains without the table. Script contains `Model.Tables["u Table ref only"].Delete();` while measure `v13 rowcount` = COUNTROWS('u Table ref only') is Used.
Fix: Count a bare table name in DAX as use of the table (all functions) and show "Used in: ..."; make the verifier resolve table references too; let the script print its "// Skipped: removing ... would break ..." line.
Source: P C1, P C2, F C2, F C3

### M2 · Blocker
Claim: Intermediate snowflake and bridge tables that carry the filter between a used dimension and the fact over two or more hops are labelled "Looks unused", are picked by "Select candidates", and the copied script deletes them.
Repro: http://localhost:8102/?lang=en · 1366x800 · load <calisma>/measure/F/in/Snowflake Bridge.pbit. 1) Tables tab. 2) "Select candidates". 3) "Copy Tabular Editor script". 4) Compare with the relationships in the file and the fields of visuals "Rev by Category" (Category[Category Name]) and "Rev by Customer" (Customer[Customer Name]).
Look for: "6 of 9 tables look unused"; Product, Subcategory, Account and Account Customer Bridge each say "None of its columns or measures are used. Its 2 relationship(s) go too."; script has Model.Tables["Product"].Delete(); and the same for Subcategory, Account, Account Customer Bridge.
Fix: Treat every table on a relationship path between two used tables as used ("carries the filter between X and Y").
Source: only F C1

### M3 · Blocker
Claim: References that differ in letter case with Turkish İ/i or I/ı are not matched (model culture tr-TR, PBIT and TMDL PBIP): the referenced measures are reported unused, removed from the cleaned copy, and verification passes with "no broken references".
Repro: http://localhost:8102/?lang=en · 1280x900 · (a) load <calisma>/measure/P/fx/08_turkce_ve_sayfalar.pbit, press "Select candidates" on Measures, "Build and verify the copy", download, read DataModelSchema. (b) load <calisma>/measure/P/fx/05_satis_pbip.zip, "Select candidates", Build, download the ZIP, open tables/Satış.tmdl.
Look for: (a) "Satış İadesi" and "Iskonto Oranı" = Looks unused; "Verification passed", "Measures 13 → 10"; the copy still has measure V İ/i = [satış iadesi] (and V I/ı = [ıskonto oranı]), both in a table visual, without the measures they name. (b) `u indirim oranı` and `u İSKONTO` = Looks unused and missing from the copy, which keeps `measure 'v büyük' = [U İNDİRİM ORANI] + [u iskonto]`; "✓ No broken references in the remaining formulas".
Fix: Fold names with the model culture (tr: İ→i, I→ı) as well as invariant folding; treat either match as use.
Source: only P C3, C4

### M4 · Blocker
Claim: Measures used by a calculation group's "no selection" or "multiple or empty selection" expression are reported unused and removed from the copy with "Verification passed".
Repro: http://localhost:8102/?lang=en · 1280x900 · load <calisma>/measure/P/fx/04_sahte_gecti.pbit. "Select candidates" on Measures (Fallback may be pre-ticked). Build, download, read DataModelSchema. Also load <calisma>/measure/P/fx/01_dax_kenar.pbit and look at measure "u noselection".
Look for: Fallback = "Not found in visuals, filters or formulas"; "Verification passed"; in the copy Metric Switch calculationGroup.multipleOrEmptySelectionExpression is still [Fallback] while the measure is gone.
Fix: Scan noSelectionExpression and multipleOrEmptySelectionExpression (and their format strings).
Source: only P C5

### M5 · Blocker
Claim: Columns that define a calendar (calendar-based time intelligence, `calendars` on the date table) are reported unused; calculated ones are deleted from the copy, leaving the calendar pointing at missing columns, and verification passes.
Repro: http://localhost:8102/?lang=en · 1280x900 · load <calisma>/measure/P/fx/04_sahte_gecti.pbit. Columns tab: tick Calendar[Fiscal Year], [Fiscal Month], [Fiscal Month Name]. Build, download, read DataModelSchema.
Look for: "Nothing breaks in the files you loaded"; "Verification passed"; in the copy Calendar.calendars[0].calendarColumnGroups still names Fiscal Year / Fiscal Month while the columns are gone. Measure YTD Fiscal = TOTALYTD([Total Sales],'Fiscal') is in a visual.
Fix: Treat the primary/associated columns of calendarColumnGroups as used; link a calendar name in DAX to its columns.
Source: only P C6

### M6 · Blocker
Claim: A table whose Power Query is the source of another, used table is reported unused, and the script deletes it with "Nothing breaks".
Repro: http://localhost:8102/?lang=en · 1280x900 · load <calisma>/measure/P/fx/03_butunluk.pbit. Clear selection; Tables tab: tick Old Targets; "Copy Tabular Editor script". Compare with the M code of table Merged (Document > Sources).
Look for: "Nothing breaks in the files you loaded." and `Model.Tables["Old Targets"].Delete();` while Merged (T2 is in a visual) has M `Source = #"Old Targets"`.
Fix: Use the M query references: "Old Targets is the source query of Merged; turn off load instead of deleting".
Source: only P C7

### M7 · Blocker
Claim: Columns that another used Power Query query joins on or expands are listed as unused and are in the copied "Power Query step", while the panel says nothing breaks.
Repro: http://localhost:8102/?lang=en · 1366x800 · load <calisma>/measure/F/in/Merge Trap.pbit. 1) Columns tab > "Select candidates". 2) "Copy Power Query step". 3) Compare with Document > Sources > "Orders · M code". Second file: <calisma>/measure/P/fx/03_butunluk.pbit, Clear selection, Columns tab: tick Old Targets[Year], "Copy Power Query step", compare with the M of Merged.
Look for: `// Customers = Table.RemoveColumns(#"Previous step", {"City", "Cust Key", "Segment Code"})` and "Nothing breaks in the files you loaded.", while Orders M joins Customers on "Cust Key" and expands "Segment Code". Second file: `// Old Targets = Table.RemoveColumns(#"Previous step", {"Year"})`, while Merged does NestedJoin(Source, {"Year"}, ...) on that query.
Fix: Scan M of other queries for joins, expands and field access on this query; mark such columns "used in Power Query: Orders" and warn.
Source: P C10, F C4

### M8 · Blocker
Claim: The cleaned copy keeps metadata that points at deleted objects: object-level security column permissions (the secured column itself is offered as unused), perspective entries of a deleted hierarchy, and translations (cultures) of deleted measures, columns, hierarchy levels and tables. Both PBIT and TMDL PBIP; verification still passes.
Repro: http://localhost:8102/?lang=en · 1366x800 · (a) load <calisma>/measure/F/in/Dangling.pbit; "Select candidates" on Measures and on Columns; Build, download, read DataModelSchema (UTF-16LE JSON). (b) load <calisma>/measure/F/in/HR pbip.zip; "Select candidates" on Measures; Build, download the ZIP, open HR.SemanticModel/definition/cultures/tr-TR.tmdl and Employee.tmdl. (c) load <calisma>/measure/P/fx/04_sahte_gecti.pbit; Columns tab: tick Sales[Secret Margin]; keep Old Draft ticked on Measures; Build, read DataModelSchema. (d) load <calisma>/measure/P/fx/05_satis_pbip.zip; tick column 'x ols hesap'; Build, open roles/Bölge Müdürü.tmdl. Fuller translation case: <calisma>/measure/P/fx/03_butunluk.pbit.
Look for: "Verification passed" each time. (a) Sales has only columns Amt, D left, but roles[R].tablePermissions[Sales].columnPermissions has "Secret Calc", perspectives[P] has hierarchy "Band H", cultures[tr-TR] has Band and Old M. (b) measure 'It''s unused' / caption Kullanılmayan still in tr-TR.tmdl, measure gone from Employee.tmdl. (c) columnPermissions still = Secret Margin, cultures[0] still lists "Old Draft". (d) `columnPermission 'x ols hesap'` still there.
Fix: Remove the matching columnPermissions, perspective and translation entries with the object (or show OLS as use, "In security role"); add a "no metadata names a missing object" check to the verification.
Source: P C8, P C12, F C5, F C6

### M9 · Blocker
Claim: With a model file plus a separate thin report, verification wrongly fails: the copy is rescanned without the separately loaded report.
Repro: http://localhost:8102/?lang=en · 1280x900 · load <calisma>/measure/P/fx/02_model.bim and <calisma>/measure/P/fx/bad/canli_baglanti.pbix together; "Select candidates"; Build. Also <calisma>/measure/P/fx/04_sahte_gecti.pbit with <calisma>/measure/P/fx/bad/canli_baglanti.pbix.
Look for: "Verification found problems", "✗ No other item was lost: Sales[Rapor Ölçüsü]", "✗ Every used item is still used: Sales[u cat], ... and 29 more", although none of those were selected.
Fix: Rescan the copy together with every report that was linked in the first scan.
Source: only P C9

### M10 · Major
Claim: Passwords and API keys in connection strings, URLs and parameters are shown in plain text on the Sources tab and in both handover files; the warning mentions only server names and file paths.
Repro: http://localhost:8102/?lang=en · 1280x900 · load <calisma>/measure/P/fx/07_kaynaklar.pbit; Document > Sources; Download Markdown and Printable page. Also <calisma>/measure/F/in/Orders Traps.pbit and <calisma>/measure/F/in/Retail Inherited.pbit, same steps.
Look for: "dsn=Netsis;uid=sa;pwd=Gizli123", "...password=Parola9", "orders?apikey=SECRET123KEY", "ApiKey = SUPERSECRET"; Orders Traps: "dsn=ERP;uid=sa;pwd=Secret99", "?api_key=ABC123TOKEN", "srv-old;Password=Passw0rd!"; Retail: "ApiKey = sk-live-SECRET123". Note: "The document contains server names and file paths; review it before sharing."
Fix: Mask pwd/password/key/apikey/token values and parameters that look like secrets (***); mention secrets in the warning.
Source: P C20, F C12

### M11 · Major
Claim: "group by column" columns (relatedColumnDetails.groupByColumns) of a used column, including the hidden "Fields" column of every field parameter, are reported unused and go into the cleanup list; a calculated one is removed while the used column keeps pointing at it.
Repro: http://localhost:8102/?lang=en · 1280x900 · (a) load <calisma>/measure/P/fx/04_sahte_gecti.pbit; Columns: tick Sales[Bucket Key]; Build, download, read DataModelSchema. (b) load <calisma>/measure/F/in/Retail Inherited.pbit; Columns tab; "Select candidates". (c) load <calisma>/measure/P/fx/01_dax_kenar.pbit; Columns: Satış Tablosu[u groupby], u FieldParam[u Alanlar].
Look for: (a) Bucket Key "Looks unused", "Verification passed", copy has Bucket.relatedColumnDetails.groupByColumns = Bucket Key and no such column. (b) row "Metric Fields · Metric Picker · Not found in visuals, filters or formulas. · Looks unused"; cleanup list contains Metric Picker[Metric Fields], while Metric Picker[Metric Picker] is in a slicer and its groupByColumns names Metric Fields. (c) both "Looks unused".
Fix: Treat groupByColumns / ParameterMetadata columns as used, like sort-by columns ("needed by field parameter Metric Picker"); never offer field parameter columns.
Source: P C11, F C7

### M12 · Major
Claim: Formatting kept in PBIR mobile.json is not scanned: a measure used only as a phone-layout colour is reported unused and removed, and verification passes.
Repro: http://localhost:8102/?lang=en · 1280x900 · load <calisma>/measure/P/fx/05_satis_pbip.zip; Clear selection; Measures: tick "u mobil renk"; Build; download the ZIP and open pages/p1/visuals/v1/mobile.json.
Look for: "Nothing breaks in the files you loaded", "Verification passed", "Measures 37 → 36"; mobile.json still has Property "u mobil renk".
Fix: Scan mobile.json like visual.json.
Source: only P C21

### M13 · Major
Claim: Columns used by the incremental refresh policy (sourceExpression filter or pollingExpression), by a dynamic M parameter (parameterValuesColumn) or as the base of an aggregation table (alternateOf) are reported unused and go into the Power Query removal step.
Repro: http://localhost:8102/?lang=en · 1280x900 · (a) load <calisma>/measure/P/fx/09_diger.pbit, Columns tab, then tick the three columns below; Tables tab. (b) load <calisma>/measure/F/in/Orders Traps.pbit; Columns tab > "Select candidates"; "Copy Power Query step"; compare with refreshPolicy of table Fact Orders in the file.
Look for: (a) Sales[u Range Key], ParamList[u DynParam], Detail[u Base Brand] = "Not found in visuals, filters or formulas"; "Nothing breaks"; tables ParamList and Detail = Looks unused. (b) "Modified At · Fact Orders · ... · Looks unused"; the copied step for Fact Orders contains "Modified At", which refreshPolicy.pollingExpression reads.
Fix: Read refreshPolicy sourceExpression and pollingExpression, parameterValuesColumn and alternateOf as usage; until then list them under "It cannot see".
Source: P C23, F C17

### M14 · Major
Claim: A column that is a level of a hierarchy used in a visual is listed as unused with no mention of the hierarchy.
Repro: http://localhost:8102/?lang=en · 1366x800 · load <calisma>/measure/F/in/Retail Inherited.pbit. Columns tab > Subcategory; expand it. Compare with hierarchy "Prod H" of Product and the bar chart "Hier" in the file.
Look for: "Subcategory · Product · Not found in visuals, filters or formulas. · Looks unused", while Prod H = Category > Subcategory is on "Hier".
Fix: Show "Level 2 of hierarchy Prod H (used in Hier)" and status Check.
Source: only F C23

### M15 · Major
Claim: Verification ticks "No broken references in the remaining formulas" and "Every report field is still in the model" for models that already have formulas with missing references and visuals with missing fields.
Repro: http://localhost:8102/?lang=en · 1280x900 · (a) load <calisma>/measure/P/fx/09_diger.pbit (a visual uses Sales[Deleted Measure] and Nope[Col], neither in the model); Build. (b) load <calisma>/measure/P/fx/06_aciklama.pbit; "Select candidates"; Build. (c) load <calisma>/measure/F/in/Retail Inherited.pbit; "Select candidates"; Build.
Look for: (a) "✓ Every report field is still in the model"; also check Document > Pages and Things to watch for any mention of the two fields, and the Clean up page for "field(s) used in the report but missing from the model". (b) "✓ No broken references in the remaining formulas" with used measure Broken = SUM(Sales[Does Not Exist]) + [No Measure]. (c) both ticks, with measure Broken One = [Does Not Exist] + SUM(Sales[Gone]) and "1 field(s) used in the report but missing from the model: Deleted Measure" on the same page.
Fix: Word the checks "No new broken references" / "No field became missing because of the cleanup (2 were already missing)" and list the ones that were already there.
Source: P C13, P C14, F C10

### M16 · Major
Claim: References in formulas to measures or columns that do not exist are not reported anywhere (Clean up, Measure explanations, Things to watch, handover).
Repro: http://localhost:8102/?lang=en · 1366x800 · load <calisma>/measure/F/in/Retail Inherited.pbit. 1) Expand Broken One in Clean up. 2) Document > Measure explanations > Broken One. 3) Download Markdown > "Things to watch". Also <calisma>/measure/P/fx/06_aciklama.pbit, measure Broken.
Look for: Status "Used"; explanation "The [Does Not Exist] measure plus the sum of Sales[Gone]." with no warning; "Things to watch" has no line about it. 06_aciklama: "The sum of Sales[Does Not Exist] plus the [No Measure] measure." with no warning.
Fix: Add a "Broken formula references" warning in both modes and the handover.
Source: P C14, F C11

### M17 · Major
Claim: "✓ The selected items are gone from the copy" and "Verification passed" are shown even when most selected items were not removed.
Repro: http://localhost:8102/?lang=en · 1280x900 · load <calisma>/measure/P/fx/01_dax_kenar.pbit; "Select candidates" on all three tabs; Build; open "Not removed automatically". Same with <calisma>/measure/F/in/Retail Inherited.pbit.
Look for: 01_dax_kenar: "Measures 63 → 55 · Columns 47 → 47 · Tables 10 → 10", the ticked line, and "Not removed automatically (17)" on the same card. Retail: "28 item(s) selected", the ticked line, "Not removed automatically (20)".
Fix: Say "8 removed, 20 left for you to do (Power Query)" in the heading, tick only what was removed, and do not call it a full pass.
Source: P C15, F C9

### M18 · Major
Claim: The app proposes a calculated table for removal and its own verification then fails because of that choice: the key column of the relationship that went with the table is counted as a lost used item.
Repro: http://localhost:8102/?lang=en · 1366x800 · load <calisma>/measure/F/in/Dangling.pbit; "Select candidates" on Measures, Columns and Tables; Build; download and check whether Sales[D] is still in the copy. Also <calisma>/measure/P/fx/03_butunluk.pbit, same steps.
Look for: "Verification found problems ... ✗ Every used item is still used: Sales[D]" although the column is in the copy. 03_butunluk: "✗ Every used item is still used: Sales[x calc rel]" (relationship of table x ct orphan).
Fix: Do not count the key of a removed relationship as a lost used item, or keep such tables out of the candidates.
Source: P C26, F C30

### M19 · Major
Claim: When verification fails, the copy is still offered with the same primary Download button and the same next step, with no advice on what to change.
Repro: http://localhost:8102/?lang=en · 1280x900 · load <calisma>/measure/P/fx/03_butunluk.pbit; "Select candidates" on all tabs; Build. Also <calisma>/measure/F/in/Dangling.pbit, same steps.
Look for: "Verification found problems" followed by "Download 03_butunluk.clean.pbit" (or "Download Dangling.clean.pbit") and "Next: open the copy in Power BI Desktop".
Fix: Make it a secondary "Download anyway" and say which tick to remove.
Source: P C26, F C30

### M20 · Major
Claim: The overview map stops at 600 squares without saying so, so a model with 893 used measures looks entirely unused.
Repro: http://localhost:8102/?lang=en · 1366x800 · load <calisma>/measure/F/in/edge/Big.pbit. Count button.cell[data-jump] and their data-s values.
Look for: 600 squares, all data-s="unused"; the chips below say "2400 All, 1083 Looks unused, 424 Chained, 362 Indirect use, 531 Used".
Fix: Scale the map (one square = n items, proportional by status) or label it "first 600 of 2400".
Source: only F C19

### M21 · Major
Claim: Measures on a page that a visible button opens, or that a visual uses as its report tooltip, are only called "Only on a hidden page", with no hint that readers reach that page.
Repro: http://localhost:8102/?lang=en · 1280x900 · load <calisma>/measure/P/fx/08_turkce_ve_sayfalar.pbit (page Ana has a PageNavigation button to page Nav and a table whose report tooltip is page VT). Measures tab.
Look for: "nav target" → Check, "Only on a hidden page: Nav"; "tt by visualTooltip" → Check, "Only on a hidden page: VT".
Fix: Follow visualLink.navigationSection and visualTooltip.section; status Used, reason "opened by a button on Ana".
Source: only P C22

### M22 · Major
Claim: Measures are grouped as "same formula" because white space is ignored inside brackets and inside text/format strings: SUM(Sales[a b]) = SUM(Sales[ab]), FORMAT([T],"0 %") = FORMAT([T],"0%"), FORMAT(..,"dd mm") = FORMAT(..,"ddmm"), "a b" = "ab". Also written into the handover document.
Repro: http://localhost:8102/?lang=en · 1280x900 · load <calisma>/measure/P/fx/09_diger.pbit; read the banner above the list (S1, S2, GDP, GDP2). Load <calisma>/measure/P/fx/07_kaynaklar.pbit (Spaced A, Spaced B); Document > Download Markdown.
Look for: "2 group(s) of measures with the same formula" with "S1 = S2" and GDP = GDP2, and "Keep one and point the others to it"; handover line "Measures with the same formula: Spaced A = Spaced B".
Fix: Ignore white space only outside [..], '..' and "..".
Source: only P C18, C19

### M23 · Major
Claim: Measures with the same expression but different format strings, KPI or detail rows are reported as the same, with advice to keep one.
Repro: http://localhost:8102/?lang=en · 1366x800 · load <calisma>/measure/F/in/Retail Inherited.pbit. Read the box above the list. Compare the three measures in the file (kpi, formatStringDefinition, detailRowsDefinition).
Look for: "Measures that compute the same thing cause confusion. Keep one and point the others to it: Sales KPI = Sales Dynamic Fmt = With Detail Rows".
Fix: Compare format string, KPI and detail rows too; list such cases separately as "same formula, different formatting".
Source: only F C22

### M24 · Major
Claim: For an unused column of a calculated table the cleaned-copy report says "data column; remove it in Power Query", while the script says to change the table's DAX formula.
Repro: http://localhost:8102/?lang=en · 1280x900 · load <calisma>/measure/P/fx/01_dax_kenar.pbit; Columns: tick u CalcTable[x ct unused]; "Copy Tabular Editor script"; Build; open "Not removed automatically". Also <calisma>/measure/F/in/Retail Inherited.pbit: Columns > "Select candidates", same steps, Metric Picker[Metric Fields].
Look for: Report: "u CalcTable[x ct unused] · data column; remove it in Power Query" (Retail: "Metric Picker[Metric Fields] · data column; remove it in Power Query"). Script: "// Skipped (column of a calculated table; remove it from the table's DAX formula): ...".
Fix: Use the script wording in both places.
Source: P C24, F C8

### M25 · Major
Claim: Selecting two calculated tables, one built from the other, gives a wrong removal order.
Repro: http://localhost:8102/?lang=en · 1280x900 · load <calisma>/measure/P/fx/03_butunluk.pbit; Tables: tick x ct orphan and x ct orphan2 (= 'x ct orphan'); "Copy Tabular Editor script".
Look for: The script deletes x ct orphan first, then x ct orphan2, under the comment "Order matters: an item is removed before the items it uses."
Fix: Order tables by table references.
Source: only P C25

### M26 · Major
Claim: Loading a second file does not switch to it: results stay on the first file while the new name is only added to a chip list.
Repro: http://localhost:8102/?lang=en · 1280x900 · load <calisma>/measure/P/fx/04_sahte_gecti.pbit, then load <calisma>/measure/P/fx/06_aciklama.pbit with "Choose file".
Look for: Counters stay "Measures 7 · Columns 15 · Tables 6"; Model dropdown still 04_sahte_gecti.
Fix: Select the newest model after load.
Source: only P C16

### M27 · Major
Claim: Loading model.bim and report.json together, a combination the page lists as supported, shows a warning that the report cannot be read although it was read.
Repro: http://localhost:8102/?lang=en · 1280x900 · choose <calisma>/measure/P/fx/06/model.bim and <calisma>/measure/P/fx/06/report.json together. Also <calisma>/measure/F/in/edge/model.bim and <calisma>/measure/F/in/edge/report.json together.
Look for: "PBIP files chosen without their folders ... the report cannot be read" together with "Based on the 1 report(s) you loaded (4 pages, 12 visuals)" (second pair: "1 pages, 15 visuals"). The table "What does each file type show?" has a row model.bim + report.json.
Fix: Show the warning only when PBIR page/visual files are missing.
Source: P C33, F C29

### M28 · Major
Claim: In Measure explanations and the handover document, measures that feed visuals only through other measures are labelled "Not used in any visual", with the same wording as really unused ones; the handover has no status per measure.
Repro: http://localhost:8102/?lang=en · 1280x900 · sample; Document > Measure explanations > Sales LY and Total Cost; Download Markdown and find Total Cost, Sales LY and Test Measure. Compare with Total Cost in Clean up.
Look for: "Indirect use" badge next to "Used in: Not used in any visual"; markdown "Used on pages: _not used in any visual_" for Total Cost and also for Test Measure; Clean up says Total Cost "Indirect use · Used in: Gross Profit" (visual on Overview).
Fix: Add a status and route per measure: "Used through: Gross Profit (Overview)".
Source: P C27, F C25

### M29 · Major
Claim: The handover document has no list of columns and no calculated-column, calculated-table or calculation-item formulas.
Repro: http://localhost:8102/?lang=en · 1366x800 · load <calisma>/measure/F/in/Retail Inherited.pbit. Document > Download Markdown. Search "Margin Calc", "NAMEOF", "YTD".
Look for: No match for any of the three although the model has them; Sales is only "16 | 37".
Fix: Add calculated columns, calculated tables and calculation items with their DAX, and a column list with type and description.
Source: only F C26

### M30 · Major
Claim: Object-level security is left out of the "Security roles" section of the handover document.
Repro: http://localhost:8102/?lang=en · 1366x800 · load <calisma>/measure/F/in/Retail Inherited.pbit. Document > Download Markdown > section 6. Compare with the role's columnPermissions in the file (RowGUID on Sales).
Look for: Only "Managers › Customer" with its filter; nothing about Sales[RowGUID].
Fix: List columnPermissions / metadataPermission under the role.
Source: only F C27

### M31 · Major
Claim: A measure that uses no data from its home table gets that table's source as its lineage.
Repro: http://localhost:8102/?lang=en · 1280x900 · load <calisma>/measure/P/fx/04_sahte_gecti.pbit. Document > Lineage; Start from: Selected Scenarios (= COUNTROWS('Scenario'), a calculated table).
Look for: "Selected Scenarios: comes from 1 sources", SOURCE srv-01, TABLE Sales; Scenario is not in the chain.
Fix: Build the chain from referenced objects only, include whole-table references, never the home table.
Source: only P C17

### M32 · Major
Claim: A source reached through a merge with another query is missing from the list of tables it feeds and from lineage.
Repro: http://localhost:8102/?lang=en · 1366x800 · load <calisma>/measure/F/in/Merge Trap.pbit. 1) Document > Sources (also read "Orders · M code"). 2) Lineage > Start from > Rev.
Look for: Excel file D:\crm\cust.xlsx feeds only "Customers" although Orders M merges Customers; Rev lineage shows "SOURCE 1 sql-erp".
Fix: Follow query names used anywhere in the M expression, not only the first source.
Source: only F C14

### M33 · Major
Claim: A source built from a parameter plus text loses the parameter: Sql.Database(Sunucu & ".firma.local", Vt) is shown as server ".firma.local".
Repro: http://localhost:8102/?lang=en · 1280x900 · load <calisma>/measure/P/fx/07_kaynaklar.pbit; Document > Sources; Download Markdown (access checklist).
Look for: Row "SQL Server .firma.local, database: DWH, feeds Param"; parameter Sunucu = srv-9 is listed below. Same value in the access checklist.
Fix: Join known parameter values, or show "Sunucu & .firma.local".
Source: only P C29

### M34 · Major
Claim: A table loaded from a legacy provider data source (partition type query) is missing from the Sources tab and the handover sources.
Repro: http://localhost:8102/?lang=en · 1280x900 · load <calisma>/measure/P/fx/07_kaynaklar.pbit; Document > Sources; look for Legacy (data source DS1, server legacysrv); Download Markdown.
Look for: Table Legacy appears in Tables only; not in sources nor in "Queries without a direct source".
Fix: Read model.dataSources, or list it as "source not recognised".
Source: only P C31

### M35 · Major
Claim: A DirectLake table is not linked to its source.
Repro: http://localhost:8102/?lang=en · 1366x800 · load <calisma>/measure/F/in/Orders Traps.pbit. Document > Sources; look for DirectLakeT (entity partition, expressionSource "DatabaseQuery").
Look for: Row "SQL Server · xyz.datawarehouse.fabric.microsoft.com · database: lh" has an empty "Feeds tables" cell and DirectLakeT appears nowhere on the tab.
Fix: Resolve entity partitions through expressionSource.
Source: only F C16

### M36 · Major
Claim: A Fabric Warehouse query is described as having no external source.
Repro: http://localhost:8102/?lang=en · 1366x800 · load <calisma>/measure/F/in/Orders Traps.pbit. Document > Sources > "Queries without a direct source"; open the M code of S Fabric.
Look for: "S Fabric · Generated in Power Query; no external source" for M `Source = Fabric.Warehouse(null)`.
Fix: Recognise Fabric.Warehouse, Lakehouse.Contents and SapHana.Database; never say "no external source" for an unknown *.Database / *.Warehouse call.
Source: only F C15

### M37 · Major
Claim: A web API source is listed as type "File".
Repro: http://localhost:8102/?lang=en · 1280x900 · load <calisma>/measure/P/fx/07_kaynaklar.pbit; Document > Sources. Also <calisma>/measure/F/in/Orders Traps.pbit, row https://api.example.com.
Look for: "File  https://api.firma.com" for Json.Document(Web.Contents(...)); type "File" for https://api.example.com, whose RelativePath ("v1/x") is not shown either.
Fix: Type "Web / API" and append RelativePath.
Source: P C30, F C37

### M38 · Major
Claim: A date parameter that has a value in the file is shown as having no value.
Repro: http://localhost:8102/?lang=en · 1366x800 · load <calisma>/measure/F/in/Retail Inherited.pbit. Document > Sources > Parameters. Compare with the RangeStart expression in the file (#datetime(2024, 1, 1, 0, 0, 0) meta [...]). Also <calisma>/measure/F/in/Orders Traps.pbit (RangeStart, RangeEnd).
Look for: "RangeStart = (no value; possibly a template file)".
Fix: Parse #datetime / #date / #duration literals.
Source: only F C13

### M39 · Major
Claim: With more than about 50 tables the diagram is replaced by a promise of a list, but no relationship list is shown.
Repro: http://localhost:8102/?lang=en · 1366x800 · load <calisma>/measure/F/in/edge/Big.pbit (59 relationships). Document > Tables and relationships.
Look for: "60 tables; showing a list instead of a diagram." followed by "Things to watch" and a table with only name, columns, measures, description; no relationship on the page.
Fix: Show the relationships table that the handover file already has.
Source: only F C18

### M40 · Major
Claim: The document view has no model selector and does not name the model, so with two models loaded only one can be documented from there.
Repro: http://localhost:8102/?lang=en · 1366x800 · "Choose file" > select both <calisma>/measure/F/in/Merge Trap.pbit and <calisma>/measure/F/in/HR pbip.zip. Click Document.
Look for: #modelSelect is visible in Clean up and hidden in Document; the page shows "3 tables, 15 measures..." without naming the model.
Fix: Keep the Model selector, or at least the model name, in both modes.
Source: only F C20

### M41 · Major
Claim: A measure whose column name starts with the word "Return" gets no automatic explanation.
Repro: http://localhost:8102/?lang=en · 1366x800 · load <calisma>/measure/F/in/Merge Trap.pbit. Document > Measure explanations > Return Reasons; compare with Distinct Segs. Also <calisma>/measure/F/in/Retail Inherited.pbit, the measure with SUM(Sales[Return Amount]).
Look for: Return Reasons = DISTINCTCOUNT(Orders[Return Reason]): "Could not be explained automatically; read the formula." Distinct Segs = DISTINCTCOUNT(Orders[Segment]): "The number of distinct values in Orders[Segment]."
Fix: Ignore text inside [ ] and quotes when looking for VAR/RETURN.
Source: only F C21

### M42 · Major
Claim: PBIP pages are not listed in the report's page order.
Repro: http://localhost:8102/?lang=en · 1366x800 · "Choose PBIP folder" > <calisma>/measure/F/in/pbip. Document > Pages. Compare with pageOrder in definition/pages/pages.json. Also the handover file.
Look for: First "Salary Detail hidden page", then "HR Overview", while pageOrder is ["p1","p2"] and p1 is HR Overview.
Fix: Sort by pageOrder.
Source: only F C28

### M43 · Major
Claim: "Copy full result for Excel" loses the quotes of formulas that start with a text when pasted.
Repro: http://localhost:8102/?lang=en · 1280x900 · sample; "Copy full result for Excel"; paste in Excel (or parse the clipboard with Python csv dialect excel-tab).
Look for: Clipboard cell `"Region: " & SELECTEDVALUE(Store[Region], "All")` becomes `Region:  & SELECTEDVALUE(Store[Region], "All")`.
Fix: Quote such cells and double the inner quotes.
Source: only P C28

### M44 · Major
Claim: In the Excel copy, line breaks in formulas are turned into spaces, so a leading // comment swallows the rest of the formula.
Repro: http://localhost:8102/?lang=en · 1280x900 · sample; "Copy full result for Excel"; read the Gap to Target row. Compare with the formula on screen.
Look for: `// left over from the 2023 budget work [Total Sales] - [Old Target]` on one line; on screen it is two lines.
Fix: Quote the cell and keep the line breaks, or drop/convert comments.
Source: P C38, F C24

### M45 · Major
Claim: "n/m items used" on the Tables tab does not match the Columns tab: relationship key columns are "Indirect use" there but are not counted.
Repro: http://localhost:8102/?lang=en · 1280x900 · sample; Columns and Tables tabs; compare Sales, Product, Store and Calendar.
Look for: Tables: Sales "13/25 items used", Product "2/5", Store "1/3". Used or Indirect use on the other tabs: Sales 10 measures + 6 columns (Amount, Cost, OrderNo, Date, ProductKey, StoreKey) = 16; Product 3 (Category, Product Name, ProductKey); Store 2 (Region, StoreKey). Calendar shows 4/5.
Fix: Count relationship keys, or write "13 used + 3 relationship keys of 25".
Source: P C32, F C32

### M46 · Major
Claim: Search in Turkish does not match upper case: typing SATIŞ does not find "Satış İadesi" or items of table Satış.
Repro: http://localhost:8102/?lang=tr · 1280x900 · load <calisma>/measure/P/fx/08_turkce_ve_sayfalar.pbit; Measures tab; type SATIŞ, then satış.
Look for: SATIŞ → only "V tablo" (its formula has SATIŞ), although every measure belongs to table Satış; compare with the result for satış.
Fix: Fold with Turkish rules on both sides.
Source: only P C34

### M47 · Major
Claim: A long formula line makes the whole page wider than the phone; the page scrolls sideways (with the sample already at 320 px).
Repro: http://localhost:8102/?lang=en · 390x844 · load <calisma>/measure/P/fx/06_aciklama.pbit; first open row is LongVar; read document.documentElement.scrollWidth. Also 320x640 with the sample.
Look for: 390 px: scrollWidth 632, innerWidth 390, PRE.dax reaches 632. 320 px: scrollWidth 351, clientWidth 320, the "// left over from the 2023 budget work" box sticks out of its card.
Fix: min-width:0 on the grid child; overflow-x:auto and max-width:100% on the formula box.
Source: P C35, F C51

### M48 · Major
Claim: Pressing a filter chip or a lineage item with the keyboard throws focus to the page body.
Repro: http://localhost:8102/?lang=en · 1280x900 · sample. 1) Focus chip "4 Looks unused", press Enter, read document.activeElement. 2) Document > Lineage; focus a source chip; Enter; read it again.
Look for: document.activeElement is BODY in both cases (also for chip "16 All").
Fix: Put focus back on the same chip / the redrawn item after re-render.
Source: P C36, P C37, F C54

### M49 · Minor
Claim: A table is called unused while the Columns tab says all of its columns are used.
Repro: http://localhost:8102/?lang=en · 1366x800 · load <calisma>/measure/F/in/Calc Bridge.pbit. Columns tab: Raw[AcctKey], Raw[CustKey]. Tables tab: Raw.
Look for: Columns: "Indirect use · Used in: Bridge[AcctKey], Bridge[CustKey]". Table Raw: "None of its columns or measures are used. · Looks unused".
Fix: Take the table status from the statuses of its columns.
Source: only F C31

### M50 · Minor
Claim: A column name defined inside ADDCOLUMNS is taken for the measure with the same name, so an unused measure shows as used.
Repro: http://localhost:8102/?lang=en · 1366x800 · load <calisma>/measure/F/in/Retail Inherited.pbit. Measures tab > Virtual Dead. Virtual Col = SUMX(ADDCOLUMNS(VALUES(Product[Name]), "Virtual Dead", 1), [Virtual Dead]).
Look for: "Virtual Dead · Used in: Virtual Col · Indirect use".
Fix: Detect column names created in the same expression and show status Check.
Source: only F C42

### M51 · Minor
Claim: COUNT is explained as counting numeric values, but DAX COUNT counts every non-blank number, date or text.
Repro: http://localhost:8102/?lang=en · 1280x900 · load <calisma>/measure/P/fx/06_aciklama.pbit; Document > Measure explanations > Cnt = COUNT(Sales[Code]) (text column). Also ?lang=tr.
Look for: "The number of non-blank (numeric) values in Sales[Code]." TR: "dolu (sayısal) değer sayısı".
Fix: "The number of non-blank values".
Source: only P C42

### M52 · Minor
Claim: A card whose measure is missing is counted as a text box, image or shape and left out of the Pages list.
Repro: http://localhost:8102/?lang=en · 1366x800 · load <calisma>/measure/F/in/Retail Inherited.pbit. Document: read the heading and the Pages tab. Compare with the visuals in the file (one textbox, one shape, card "Ghost card" on Sales[Deleted Measure]).
Look for: "12 visuals in the report (+3 text boxes, images or shapes that use no model data)"; Pages has no "Ghost card".
Fix: List the visual with "missing field: Deleted Measure".
Source: only F C34

### M53 · Minor
Claim: The warning about report fields missing from the model sits below the whole item list and does not name the visual or page.
Repro: http://localhost:8102/?lang=en · 1366x800 · load <calisma>/measure/F/in/Retail Inherited.pbit. Scroll past the last of 37 rows.
Look for: "1 field(s) used in the report but missing from the model" is under the With Detail Rows row, not near the verdict.
Fix: Move it next to the other notices at the top and name the page and visual.
Source: only F C35

### M54 · Minor
Claim: A PBIX whose model cannot be read is counted as a report of another loaded model.
Repro: http://localhost:8102/?lang=en · 1280x900 · load <calisma>/measure/P/fx/10_buyuk.pbit, then <calisma>/measure/P/fx/bad/bozuk_model.pbix (empty report).
Look for: "Based on the 2 report(s) you loaded (30 pages...)" and "bozuk_model assumed to use the 10_buyuk model".
Fix: Do not link automatically when the file has its own (unreadable) model.
Source: only P C47

### M55 · Minor
Claim: The summary line and the table list of the same handover file give different measure counts.
Repro: http://localhost:8102/?lang=en · 1366x800 · load <calisma>/measure/F/in/Retail Inherited.pbit. Document > Download Markdown. Compare with the count in Clean up.
Look for: Summary "9 tables, 36 measures"; table row "Sales | 16 | 37"; Clean up says 37.
Fix: Write "36 model measures + 1 report measure" in all places.
Source: only F C33

### M56 · Minor
Claim: Auto date/time tables are dropped from all counts without a word, yet appear in the handover relationships.
Repro: http://localhost:8102/?lang=en · 1366x800 · load <calisma>/measure/F/in/Orders Traps.pbit. Search the page for LocalDateTable. Download Markdown > Relationships and table list. Compare with the number of tables in the file.
Look for: "Tables 24" (25 in the file), no mention of auto date/time; Markdown row "Fact Orders[Order Date] → LocalDateTable_1234[Date]" while that table is not in the table list.
Fix: Add a notice "1 hidden auto date table; turn off Auto date/time" and treat the relationship list the same way.
Source: only F C36

### M57 · Minor
Claim: One server and database written in different case counts as two sources, so the source count is too high and the second row has no database.
Repro: http://localhost:8102/?lang=en · 1280x900 · load <calisma>/measure/P/fx/07_kaynaklar.pbit; Document > Sources.
Look for: Rows "SQL Server srv-01 database: DW" and "SQL Server SRV-01" (Sql.Databases, then Name="DW"); "16 data sources".
Fix: Compare hosts case-insensitively; read the database from the navigation step.
Source: only P C39

### M58 · Minor
Claim: A CSV path built in a separate step is not recognised as a file source.
Repro: http://localhost:8102/?lang=en · 1366x800 · load <calisma>/measure/F/in/Orders Traps.pbit. Document > Sources. M of S Concat: Path = "C:\data\" & Env & ".csv"; Csv.Document(File.Contents(Path)).
Look for: "S Concat · From parameters: Env" under "Queries without a direct source".
Fix: Show "CSV file, path C:\data\{Env}.csv".
Source: only F C38

### M59 · Minor
Claim: Lineage shows the partition name under "Power Query", not the query name.
Repro: http://localhost:8102/?lang=en · 1366x800 · load <calisma>/measure/F/in/Merge Trap.pbit. Document > Lineage > Start from Rev.
Look for: "POWER QUERY 1 · Orders-p" while the table and query are named Orders.
Fix: Show the table/query name; partition names only when there is more than one.
Source: only F C43

### M60 · Minor
Claim: A table with two partitions appears twice in the query list.
Repro: http://localhost:8102/?lang=en · 1280x900 · load <calisma>/measure/P/fx/07_kaynaklar.pbit; Document > Sources.
Look for: "DQ · M code" twice.
Fix: One row per table, "(2 partitions)".
Source: only P C40

### M61 · Minor
Claim: The handover checklist asks which account connects to data typed in by hand.
Repro: http://localhost:8102/?lang=en · 1280x900 · load <calisma>/measure/P/fx/07_kaynaklar.pbit; Document > Download Markdown.
Look for: "- [ ] Access to Entered data: (location not in the file) (which account connects): ______".
Fix: Skip entered data in the access list.
Source: only P C41

### M62 · Minor
Claim: Explanations of KPI and dynamic-format measures leave out target, status and format.
Repro: http://localhost:8102/?lang=en · 1366x800 · load <calisma>/measure/F/in/HR pbip.zip. Document > Measure explanations > Goal Status (kpi with targetExpression [Target HC] and a statusExpression) and Dyn (formatStringDefinition [Fmt Pick]).
Look for: "The [Active Headcount] measure." and "The [Avg Salary] measure."
Fix: Add "KPI: target [Target HC]; status ..." and the format source.
Source: only F C40

### M63 · Minor
Claim: A SWITCH measure counts as explained with a sentence that says nothing about its logic.
Repro: http://localhost:8102/?lang=en · 1366x800 · load <calisma>/measure/F/in/Orders Traps.pbit. Document > Measure explanations > Switchy = SWITCH(TRUE(),[Orders]>100,"High",[Orders]>10,"Mid","Low").
Look for: "One of 3 results depending on conditions."; counted in "30 of 35 measures explained".
Fix: List the conditions and results, or count it as not explained.
Source: only F C41

### M64 · Minor
Claim: Relationship diagram: a line between two boxes runs through a third, so a wrong relation is read.
Repro: http://localhost:8102/?lang=en · 1280x900 · load <calisma>/measure/P/fx/07_kaynaklar.pbit; Document > Tables and relationships.
Look for: Order Param, Api, Folder, Native in one row; the bidirectional many-to-many Api–Native line passes behind Folder and looks like Api–Folder; the dashed inactive Folder–Api line cannot be seen.
Fix: Route edges around boxes or put connected tables in different rows.
Source: only P C43

### M65 · Minor
Claim: The relationship diagram is cut off at the right edge of its box with no sign that it scrolls.
Repro: http://localhost:8102/?lang=en · 1366x800 · load <calisma>/measure/F/in/Snowflake Bridge.pbit. Document > Tables and relationships. Also the sample at 390x844.
Look for: The Customer box is clipped ("2 columns · 0 m") at 1366 px with 9 tables; "Account Customer Brid…" is shortened; at 390 px the Sales box is cut in the sample.
Fix: Scale the SVG to the container, or add a visible scroll hint.
Source: only F C50

### M66 · Minor
Claim: "Things to watch" fills with one identical reassuring line per unrelated table, also for imported tables the app itself calls unused and for the only table of a model.
Repro: http://localhost:8102/?lang=en · 1280x900 · load <calisma>/measure/P/fx/07_kaynaklar.pbit; Document > Tables and relationships > Things to watch; also the handover. Same with <calisma>/measure/F/in/Orders Traps.pbit, <calisma>/measure/P/fx/06_aciklama.pbit (one-table model) and the sample (Old Targets).
Look for: 18 lines "Unrelated table: ... Normal for a slicer or parameter table."; 06_aciklama: "Unrelated table: Sales"; sample: the same text for Old Targets, which Clean up lists as "Looks unused".
Fix: Group in one line, split by status ("unrelated and unused: ..."), and show nothing for a single-table model.
Source: P C44, F C39

### M67 · Minor
Claim: A loaded file cannot be removed on its own.
Repro: http://localhost:8102/?lang=en · 1366x800 · load <calisma>/measure/F/in/HR pbip.zip, then <calisma>/measure/F/in/Merge Trap.pbit. Look at the file chips.
Look for: Chips "HR pbip.zip" and "Merge Trap.pbit" are plain text; the only reset is "Back to sample", which drops everything.
Fix: Add a remove button to each chip.
Source: P C16, F C46

### M68 · Minor
Claim: The same file chosen twice becomes two identical models with the same name in the selector.
Repro: http://localhost:8102/?lang=en · 1280x900 · load <calisma>/measure/P/fx/02_rapor_kenar.pbit twice.
Look for: Model dropdown: 02_rapor_kenar, 02_rapor_kenar; two equal chips.
Fix: Replace the earlier copy and say so.
Source: only P C46

### M69 · Minor
Claim: Reloading the page drops the loaded file and goes back to the sample without a clear notice.
Repro: http://localhost:8102/?lang=en · 1366x800 · load <calisma>/measure/F/in/Dangling.pbit. Document. Reload (F5).
Look for: Own file gone; sample lineage "Product Table" is shown again. In Document mode only the small "Sample" chip says so ("Showing sample data" is in Clean up only).
Fix: Ask before unload when a file is loaded and show the sample notice in both modes.
Source: only F C59

### M70 · Minor
Claim: "Clear selection" on one tab also clears what was ticked on the other tabs, while "Select candidates" works per tab.
Repro: http://localhost:8102/?lang=en · 1366x800 · load <calisma>/measure/F/in/Retail Inherited.pbit. "Select candidates" on Columns and Tables. Measures tab > "Clear selection". Look at the cleanup list and the other tabs.
Look for: Cleanup list shows "Select items on the left to see the removal order and its impact here."; column and table ticks are gone.
Fix: Clear the current tab, or label it "Clear all".
Source: only F C47

### M71 · Minor
Claim: "Select candidates" ticks items that the search hides.
Repro: http://localhost:8102/?lang=en · 1366x800 · load <calisma>/measure/F/in/Retail Inherited.pbit. "Clear selection". Search "zzz". "Select candidates".
Look for: List: "No items match this filter."; cleanup list: "9 item(s) selected".
Fix: Select only the visible matches while a search is on, or show the number of hidden ones.
Source: only F C48

### M72 · Minor
Claim: A legacy report.json under any other name is refused, and when loaded with a model the refusal is not mentioned.
Repro: http://localhost:8102/?lang=en · 1280x900 · choose <calisma>/measure/P/fx/02_model.bim and <calisma>/measure/P/fx/02_report.json together. Then <calisma>/measure/P/fx/02_report.json alone.
Look for: "No report found ... Load the report too"; no word that 02_report.json was ignored. Alone: "No report or model found in 02_report.json".
Fix: Detect by content (sections/config); name the ignored file.
Source: only P C45

### M73 · Minor
Claim: A damaged model.bim is reported as a file without a model.
Repro: http://localhost:8102/?lang=en · 1366x800 · load <calisma>/measure/F/in/edge/broken.bim (cut-off JSON).
Look for: "No report or model found in broken.bim. Try a PBIT, PBIX, PBIP folder or model.bim."
Fix: "broken.bim is not valid JSON (it ends early)."
Source: only F C45

### M74 · Minor
Claim: A model without tables gets a message that the model is missing.
Repro: http://localhost:8102/?lang=en · 1366x800 · load <calisma>/measure/F/in/edge/empty model.pbit (its DataModelSchema has an empty table list).
Look for: "The report uses 0 measures. Finding unused ones needs the model."
Fix: "This file's model has no tables."
Source: only F C44

### M75 · Minor
Claim: An error message shows a technical code.
Repro: http://localhost:8102/?lang=en · 1280x900 · load <calisma>/measure/P/fx/bad/bozuk_model.pbix.
Look for: "The model inside the PBIX could not be read (unknownCompression)."
Fix: Drop the code or put it in details.
Source: only P C48

### M76 · Minor
Claim: "Printable page (PDF)" makes neither a page nor a PDF: it downloads an .html file.
Repro: http://localhost:8102/?lang=en · 1280x900 · sample; Document; press "Printable page (PDF)".
Look for: Download "...-handover.html"; no tab opens, no print dialog.
Fix: Label "Download HTML (print to PDF)" or open it and print.
Source: only P C53

### M77 · Minor
Claim: At phone width the cleanup list with the result actions (copy script, Build) comes after the complete item list.
Repro: http://localhost:8102/?lang=en · 390x844 · sample; measure the top of heading "Cleanup list". Also <calisma>/measure/P/fx/10_buyuk.pbit (1500 rows) and <calisma>/measure/F/in/edge/Big.pbit.
Look for: Heading near 2900 px of 4733 in the sample; about y=17077 px with Big.pbit, while the first item is selected at the top.
Fix: Sticky bar "5 selected · Open cleanup list" on small screens.
Source: P C52, F C52

### M78 · Minor
Claim: The overview map adds one tab stop per measure before the search box.
Repro: http://localhost:8102/?lang=en · 1366x800 · load <calisma>/measure/F/in/edge/Big.pbit. Press Tab until the search box has focus (or count focusable elements before #search).
Look for: 703 focusable elements come before #search (16 of them are map squares in the sample).
Fix: Make the map one tab stop with arrow keys, or aria-hidden with the chips as the accessible version.
Source: only F C53

### M79 · Minor
Claim: Elements with role=tab do not work as tabs: arrow keys do nothing and there is no role=tabpanel or aria-controls.
Repro: http://localhost:8102/?lang=en · 1280x900 · sample; focus the Measures tab; press ArrowRight. Inspect [role=tab], [role=tablist], [role=tabpanel].
Look for: Focus stays on Measures; 3 tablists, 10 role="tab" buttons with no aria-controls and tabindex 0, 0 tabpanels.
Fix: Arrow-key roving focus and tabpanels with aria-controls/aria-labelledby, or plain buttons with aria-pressed.
Source: P C49, F C55

### M80 · Minor
Claim: The complete Document view and the whole verdict section are live regions, so each tab change or chip press announces a whole section.
Repro: http://localhost:8102/?lang=en · 1280x900 · sample; Document mode; inspect #docmode and section.verdict.
Look for: <section class="docmode" id="docmode" aria-live="polite"> wraps all tabs, lineage, tables and the form; aria-live on section.verdict.
Fix: Keep aria-live on one short status line only.
Source: P C50, F C57

### M81 · Minor
Claim: Row checkboxes are 16 x 16 px and the formula links 20 px high, below 24 px.
Repro: http://localhost:8102/?lang=en · 390x844 · sample; measure input[data-sel] (and its label) and .jump buttons in the formula.
Look for: input[data-sel] 16x16; .jump 94x20.
Fix: Give the label a 24 px or larger hit area.
Source: only P C51

### M82 · Minor
Claim: The top link bar has a Turkish label in the English version.
Repro: http://localhost:8102/?lang=en · 1366x800 · sample. Inspect the first <nav>.
Look for: <nav class="bar" aria-label="Bağlantılar"> while <html lang="en">.
Fix: Translate to "Links".
Source: only F C56

### M83 · Minor
Claim: Singular and plural are not handled in English, on screen and in the handover.
Repro: http://localhost:8102/?lang=en · 1280x900 · sample; <calisma>/measure/P/fx/06_aciklama.pbit; <calisma>/measure/F/in/Merge Trap.pbit, Document > Lineage > Rev; <calisma>/measure/F/in/Snowflake Bridge.pbit, Document > Tables and relationships.
Look for: "1 group(s) of measures", "5 item(s) selected", "1 report(s) you loaded (1 pages, 1 visuals)", "1 tables, 30 measures, 1 data sources; 1 visuals", "comes from 1 sources through 1 queries and 1 tables", "1 columns · 0 measures".
Fix: Use singular and plural forms.
Source: P C54, F C49

### M84 · Minor
Claim: In Turkish, the file name of the downloaded handover loses its Turkish letters.
Repro: http://localhost:8102/?lang=tr · 1366x800 · sample (Satış Raporu.pbit). Document > "Markdown indir". Look at the file name.
Look for: "Satis Raporu-devir-belgesi.md".
Fix: Keep UTF-8 letters in the download name.
Source: only F C58

### M85 · Minor
Claim: The Turkish sample has a measure with an English name.
Repro: http://localhost:8102/?lang=tr · 1366x800 · sample. Read the measure list.
Look for: "Test Measure" among Ciro, Eski Hedef, Stok Devir Hızı.
Fix: Name it "Deneme Ölçü".
Source: only F C58

## Hypotheses
Not verified.
- Power BI Desktop or Tabular Editor may refuse to open a model with a dangling translation, OLS permission, perspective, groupBy or calendar column, or drop it silently. (P, F)
- A legacy visual with projections/queryRef but no prototypeQuery is ignored (<calisma>/measure/P/fx/02_rapor_kenar.pbit, "u queryref only" is reported unused). Do real old reports still have such visuals? (P)
- A page binding parameter without a matching page filter (<calisma>/measure/P/fx/02_rapor_kenar.pbit, "u pagebinding") is reported unused; Desktop probably always writes the filter too. (P)
- The cleaned PBIT adds a "Report/" folder entry to the zip. Does Power BI Desktop accept it? (P)
- Bookmark-only items are "Check"; would authors expect "Used"? (P)
- The Power Query step `Table.RemoveColumns(#"Previous step", ...)` is only safe as the last step; <calisma>/measure/P/fx/06_aciklama.pbit has columns used earlier in the same query. Should the text say so? (P)
- <calisma>/measure/P/fx/01_dax_kenar.pbit shows a measure selected only by SELECTEDMEASURENAME() text as "Check / Appears as text"; good, keep. (P)
- A PBIT cleaned in the model JSON may get removed columns back on refresh if Power Query still outputs them; the app says this itself for data columns. (F)
- Pasting the Excel copy may turn formulas that start with + or @ into Excel formulas; only = and - were seen to be escaped. (F)
- "Safe removal order" matters little when the deletions run as one script; the numbered list may suggest more manual work than needed. (F)
- A user may not notice that only the Measures tab is preselected and that columns and tables need their own "Select candidates". (F)
- The word "Chained" may not be understood by first-time visitors; there is no legend for the statuses. (F)
- A saving estimate (column size, cardinality) would help a manager decide; data rows are never read, so this may be impossible for PBIT/PBIP. (F)
- Real PBIX models (compressed DataModel) could not be created; PBIX reading was tested only with thin files. (F)
