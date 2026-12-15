# ShiftFlow Data Studio: merged candidates (P + F, not verified)

URL: http://127.0.0.1:8000/ (TR), http://127.0.0.1:8000/?lang=en (EN). Wait for "Hesaplama motoru yükleniyor" to disappear (10–40 s) before each repro.
"Sample flow" = fresh page → "Örnek akışı kur" (EN "Set up the sample flow"). "Blank start" = fresh page → "Örnek veriyle boş başla".
Reviewer folders: P = `/tmp/claude-0/review/shiftflow/P/` (upload files `up/`, scripts and screenshots `s/`, downloads `dl/`, explore `evidence/`). F = `/tmp/claude-0/review/shiftflow/F/` (upload files `data/`, scripts `s*.py`, screenshots `s*.png`, downloads `out_*`). All file references below are absolute.
P worked at 1350px, F at 1366x800, both locale tr-TR unless noted.

---

## Blockers

### M1 · Blocker · Accessibility user
Source: P C1, F C18
Claim: Keyboard focus is trapped on a dataset row in "Veri kümeleri". Tab, Shift+Tab and ArrowDown keep focus on the same `<li>`, so no control after the dataset list can be reached by keyboard.
Repro: 1350px · sample flow → focus "Örnek veriyle boş başla" → Tab ×3, then Shift+Tab ×2. Also (F): blank start → "+ Dosya" `/tmp/claude-0/review/shiftflow/F/data/personel.xlsx` → focus first item in "Veri kümeleri" → Tab ×6.
Look for: `document.activeElement` stays `<li class="" tabindex="0"><span class="ds-name">Vardiya verisi…` after every key (F: `LI:Vardiya verisi …:idx0` 6×; 28 consecutive Tabs on `LI.active`).
Evidence: P `/tmp/claude-0/review/shiftflow/P/s/t15.py` (7 keys same element), `/tmp/claude-0/review/shiftflow/P/s/t14.py` (30 Tabs, 26 on the same LI); F `/tmp/claude-0/review/shiftflow/F/s14.py`, `/tmp/claude-0/review/shiftflow/F/s13.py`.
Fix: Do not re-render or refocus the list on focus/keydown. Make rows `<button>`s, or a listbox with roving tabindex where Tab leaves the list; select on Enter/Space only.

### M2 · Blocker · Daily user
Source: P C3, F C1
Claim: Uploading an .xlsx with two or more sheets does nothing: no dataset, no sheet picker, no error, no toast, no console message.
Repro: landing → "Kendi dosyanı yükle" → `/tmp/claude-0/review/shiftflow/P/up/c_twosheets.xlsx` (sheets "Rapor", "Ikinci") or `/tmp/claude-0/review/shiftflow/F/data/clean.xlsx` (sheets "Veri", "Özet") or `/tmp/claude-0/review/shiftflow/F/data/personel_2sheet.xlsx`; also via "+ Dosya" after blank start. Wait 15–60 s.
Look for: page stays on the landing hero / `#ds-list` unchanged; `#toast` (role=status) empty; `#modal` hidden. Control: one-sheet `/tmp/claude-0/review/shiftflow/P/up/clean.xlsx` loads as "clean · 3 satır"; `/tmp/claude-0/review/shiftflow/F/data/clean_1sheet.xlsx` loads "'clean_1sheet' yüklendi".
Evidence: `/tmp/claude-0/review/shiftflow/P/s/up2_c_twosheets.xlsx.png`, `/tmp/claude-0/review/shiftflow/P/s/t12.py` (polled 15 s); `/tmp/claude-0/review/shiftflow/F/s9_multisheet.png`, `/tmp/claude-0/review/shiftflow/F/s7.py` (polled 60 s), `/tmp/claude-0/review/shiftflow/F/s8.py`.
Fix: Show a sheet picker, or load the first sheet with a toast "'Rapor' sayfası yüklendi (2 sayfa var)". Show an error if reading fails.

### M3 · Blocker · Field expert
Source: F C2
Claim: ISO date text "2026-11-02 09:15" in a CSV or an xlsx text cell is read as 11 February 2026 and shown as "11.02.2026 09:15", with no warning.
Repro: 1366x800 · fresh page → upload `/tmp/claude-0/review/shiftflow/F/data/wms_1254.csv` (row 7 has "2026-11-02 09:15") or `/tmp/claude-0/review/shiftflow/F/data/wms_bom.csv` ("2026-11-02").
Look for: preview row 7 `11.02.2026 09:15` / `11.02.2026`; other rows "02.11.2026".
Evidence: `/tmp/claude-0/review/shiftflow/F/s6.py` output, `/tmp/claude-0/review/shiftflow/F/s6_wms_1254.csv.png`; `/tmp/claude-0/review/shiftflow/F/out_own.xlsx` sheet wms_1254 has `datetime(2026,2,11,9,15)`.
Fix: Detect ISO `yyyy-mm-dd` before day-first parsing. Warn when parsed dates fall far outside the file's range.

## Majors

### M4 · Major · Accessibility user
Source: P C2
Claim: "Kendi dosyanı yükle" and "+ Dosya" are `<label class="btn">` with a `hidden` file input (tabIndex -1), so a file cannot be uploaded by keyboard.
Repro: 1350px · landing → Tab through the page.
Look for: `<label class="btn">Kendi dosyanı yükle<input type="file" id="file" ... hidden=""></label> | tabIndex=-1`. Tab goes from "Örnek veriyle boş başla" straight to the dataset list.
Evidence: `/tmp/claude-0/review/shiftflow/P/s/t14.py` (A3).
Fix: A `<button>` that calls `input.click()`, or a visually-hidden (not `hidden`) focusable input with a focus ring.

### M5 · Major · Chaos user / Daily user
Source: P C4, F C45
Claim: Bad files get no or wrong feedback. P: an empty .csv and a corrupt .xlsx (text renamed) via "Kendi dosyanı yükle" are silently ignored. F: an empty CSV via "+ Dosya" shows "Değişiklik uygulanmadı. Yapıştırılan içerik boş." ("pasted" content), and a header-only CSV loads silently as "0 satır" with ✓. (The two reviewers saw different behaviour for empty.csv; entry point may differ.)
Repro: (a) landing → "Kendi dosyanı yükle" → `/tmp/claude-0/review/shiftflow/P/up/empty.csv`, then `/tmp/claude-0/review/shiftflow/P/up/notexcel.xlsx`. (b) blank start → "+ Dosya" `/tmp/claude-0/review/shiftflow/F/data/empty.csv`; then `/tmp/claude-0/review/shiftflow/F/data/headeronly.csv`.
Look for: (a) no new body text, no toast, no console error. (b) notice "Yapıştırılan içerik boş"; step "0 satır · 3 sütun" with ✓.
Evidence: `/tmp/claude-0/review/shiftflow/P/s/t11.py`, `/tmp/claude-0/review/shiftflow/P/s/t12.py`, `/tmp/claude-0/review/shiftflow/P/s/up2_empty.csv.png`, `/tmp/claude-0/review/shiftflow/P/s/up2_notexcel.xlsx.png`; `/tmp/claude-0/review/shiftflow/F/s6.py`, `/tmp/claude-0/review/shiftflow/F/s6_empty.csv.png`, `/tmp/claude-0/review/shiftflow/F/s6_headeronly.csv.png`.
Fix: Toast "Dosya okunamadı: boş / geçerli bir Excel değil"; say "Dosya boş" instead of "Yapıştırılan"; warn on 0 data rows.

### M6 · Major · Daily user
Source: P C5, F C14
Claim: The flow JSON from "Akışı indir" (ShiftFlow_akis.json) cannot be loaded back. Both file inputs accept only `.csv,.txt,.xlsx,.xlsm`; setting the JSON on `#file2` does nothing; no other import control exists.
Repro: sample flow → "Akışı indir" → reload → sample flow → set the JSON on "+ Dosya"; look for any "Akışı aç/yükle" control.
Look for: `accept=".csv,.txt,.xlsx,.xlsm"` on `#file` and `#file2`; dataset list unchanged after the upload; no message.
Evidence: `/tmp/claude-0/review/shiftflow/P/s/t24.py` ("after json"), `/tmp/claude-0/review/shiftflow/P/dl/Vardiy_ShiftFlow_akis.json`; `/tmp/claude-0/review/shiftflow/F/out_ShiftFlow_akis.json`.
Fix: Add "Akışı yükle (.json)" that restores the flow and asks for source files, or state the file is for the desktop app only.

### M7 · Major · Field expert / Daily user
Source: P C6, F C4
Claim: A WMS export with title row(s) above the header is read with the title as the header. The real header becomes a data row, every column is typed `abc`, and nothing (source option or step) can skip rows or promote the header. Footer rows such as "TOPLAM" are kept as data.
Repro: landing → upload `/tmp/claude-0/review/shiftflow/P/up/a_title.xlsx` (A1 "WMS Toplama Raporu 03.11.2026", row 2 empty, row 3 headers) or `/tmp/claude-0/review/shiftflow/F/data/wms_export.xlsx` (merged title A1:H1, "Oluşturma:" row, blank row, header row 4, "TOPLAM" footer).
Look for: columns "WMS Toplama Raporu 03.11.2026 · Sütun 2 · Sütun 3", row 1 = "Tarih | Vardiya | Adet"; F: header `WMS Toplama Raporu - Depo İstanbul abc | Sütun 2 abc …`, row 2 = "Tarih | Vardiya | …"; add-step menu has no "başlık satırı"/"satır atla".
Evidence: `/tmp/claude-0/review/shiftflow/P/s/t10.py`, `/tmp/claude-0/review/shiftflow/P/s/up_a_title.xlsx.png`; `/tmp/claude-0/review/shiftflow/F/s6_wms_export.xlsx.png`, `/tmp/claude-0/review/shiftflow/F/s6.py`.
Fix: Auto-detect the header row (first row mostly filled with strings), add "Başlık satırı: [n]" to the source step, drop footer rows like "TOPLAM".

### M8 · Major · Daily user
Source: P C7
Claim: One text value in a date column (typed "03.11.2026 08:00" or junk) turns the whole "Tarih" column from `tarih` to `abc` without warning; date comparisons and sorting become text.
Repro: landing → upload `/tmp/claude-0/review/shiftflow/P/up/b_mixed.xlsx`.
Look for: header "Tarih abc" (vs "Tarih tarih" for `/tmp/claude-0/review/shiftflow/P/up/clean.xlsx`). Step 0 shows no warning.
Evidence: `/tmp/claude-0/review/shiftflow/P/s/t10.py` (A7), `/tmp/claude-0/review/shiftflow/P/s/up_b_mixed.xlsx.png`.
Fix: Parse dd.mm.yyyy text as a date; flag non-date rows ("1 satır tarih değil: satır 7") instead of downgrading the column.

### M9 · Major · Field expert / Decision-maker
Source: P C8, F C7
Claim: "Ort. Adet/Saat" in "Personel performansı" is the plain average of (rounded) per-order rates, not total adet ÷ total hours, so per-person productivity is overstated.
Repro: sample flow → "Personel performansı".
Look for: Ayşe Kaya 121,76 vs Σadet 864 / Σdk 468 × 60 = 110,77. Selin Aydın 89,28 vs 408/292×60 = 83,84. Kerem Şen 108,02 vs 404/247×60 = 98,14. Deniz Çelik 103,54 vs 659/405×60 = 97,63. Gizem Erdem 127,32 vs 811/442×60 = 110,09. "Listede yok" 108,31 vs 104,12.
Evidence: pandas on `/tmp/claude-0/review/shiftflow/P/dl/Vardiy_ShiftFlow_rapor.xlsx` sheet "Vardiya verisi" grouped by Ad Soyad (P M1); `/tmp/claude-0/review/shiftflow/F/s3_grid.tsv` recomputed.
Fix: Weighted rate (Σadet/Σsüre×60): Grupla "Toplam Süre" + calculated `[Toplam Adet]/[Toplam Süre]*60`, or an "Ağırlıklı ortalama" aggregation; at least rename to "Ort. (sipariş bazında)".

### M10 · Major · Decision-maker
Source: P C9, F C8
Claim: Unmatched staff P019 (13 orders) and P020 (8 orders) are merged into one row "Listede yok / Listede yok" with 1.751 adet in "Personel performansı" (screen and Excel). It reads as one person in the ranking.
Repro: sample flow → "Personel performansı" row 12; also "Excel'e aktar" → sheet "Personel performansı".
Look for: "Listede yok · Listede yok · 1.751 · 108,31 · 26". Exported rows P019 13 + P020 8 = 21. Lookup warning "21 satırın karşılığı ... yok (örn. P020, P019)".
Evidence: P M2, A8; `/tmp/claude-0/review/shiftflow/F/out_export1_ShiftFlow_rapor.xlsx`.
Fix: Keep the ID in the group key or in the missing text ("Listede yok (P019)"); show unmatched rows apart from the ranking with a "21 satır eşleşmedi" note.

### M11 · Major · Decision-maker
Source: P C10, F C9
Claim: The Excel "Toplam" row sums rate columns: `=SUBTOTAL(109,K2:K187)` for Adet/Saat (≈21.597,7) on "Vardiya verisi", and `=SUBTOTAL(109,H2:H31)` for Kg/Adet in a user flow. "Hata %" (L) is left empty, so the rule is inconsistent.
Repro: sample flow → "Excel'e aktar" → sheet "Vardiya verisi", last row.
Look for: K188 `=SUBTOTAL(109,K2:K187)`; L188 empty.
Evidence: `/tmp/claude-0/review/shiftflow/P/dl/Vardiy_ShiftFlow_rapor.xlsx`; `/tmp/claude-0/review/shiftflow/F/out_export1_ShiftFlow_rapor.xlsx`, `/tmp/claude-0/review/shiftflow/F/out_own.xlsx`.
Fix: Only total additive columns; for rates/averages leave blank or write the weighted rate.

### M12 · Major · Decision-maker / Excel
Source: F C10
Claim: On the pivot sheet the AutoFilter covers the "Genel Toplam" row (A1:E8), so sorting in Excel moves the total into the data.
Repro: sample flow → "Excel'e aktar" → sheet "Bölge özeti".
Look for: `ws.auto_filter.ref == 'A1:E8'`, row 8 "Genel Toplam". Detail sheet correctly stops at A1:M187.
Evidence: `/tmp/claude-0/review/shiftflow/F/out_export1_ShiftFlow_rapor.xlsx` (openpyxl dump).
Fix: AutoFilter A1:E7; style the total row separately.

### M13 · Major · Decision-maker
Source: P C12
Claim: The Excel export writes the pivot with split groups "A Blok", "A Blok " and "a blok" as three rows with no note in the file, although the app shows the spelling warning on screen.
Repro: sample flow (do not press Düzelt) → "Excel'e aktar" → sheet "Bölge özeti".
Look for: rows `('A Blok ', 283, None, 160, 443)` and `('a blok', None, 194, 39, 233)`; no warning text in the workbook.
Evidence: `/tmp/claude-0/review/shiftflow/P/dl/Bölge _ShiftFlow_rapor.xlsx`.
Fix: Block or confirm the export while a spelling warning is open, or add a "Uyarılar" sheet.

### M14 · Major · Decision-maker
Source: P C13, F C26
Claim: "Bu adım için sorma" turns the pivot step green (✓) and removes the warning, while the table still has the three split A Blok rows.
Repro: sample flow → Bölge özeti → "Bu adım için sorma".
Look for: step icon "!" → "✓" ("✓ Pivot: … 186 → 7 satır"); `#notice` empty; rows 1, 2, 6 still "A Blok", "A Blok·", "a blok"; "Genel Toplam" unchanged.
Evidence: `/tmp/claude-0/review/shiftflow/P/s/t33.py` (A9); `/tmp/claude-0/review/shiftflow/F/s21.py`, `/tmp/claude-0/review/shiftflow/F/s1_demo.png` (before).
Fix: Keep a muted "Uyarı yok sayıldı / gizlendi" marker on the step and carry it into the export.

### M15 · Major · Daily user / Decision-maker
Source: P C14, F C47
Claim: The exported workbook carries no run information and does not mark failing rows: no fill, flag column or warnings sheet for rows failing 'Hata %' 0–10; no data date, source file, step list or warnings (21 unmatched IDs); 0 conditional formats.
Repro: sample flow → "Excel'e aktar" (row 175 out of range); or "Yeni günün verisiyle çalıştır" → step 6 "2 satır dışında (satır 26, 166)" → "Excel'e aktar".
Look for: day-2 Excel rows 27 (Hata % 11,11) and 167 (10,71) have no fill; sheetnames = the 4 datasets only; "cf 0".
Evidence: openpyxl fill check on `/tmp/claude-0/review/shiftflow/P/dl/day2_rapor.xlsx` (A10); `/tmp/claude-0/review/shiftflow/F/out_export1_ShiftFlow_rapor.xlsx`.
Fix: Highlight failing cells and add a "Kontroller" sheet listing rule, row, value, warnings, data date and source.

### M16 · Major · Daily user
Source: P C15, F C12
Claim: Every export is named `ShiftFlow_rapor.xlsx` whatever the date, shift or flow (also in EN), and the workbook has no report date or period, so daily files collide or become "(1)".
Repro: sample flow → "Excel'e aktar"; "Yeni günün verisiyle çalıştır" → "Excel'e aktar".
Look for: `suggested_filename == 'ShiftFlow_rapor.xlsx'` both times; row 1 of each sheet is only column headers.
Evidence: `/tmp/claude-0/review/shiftflow/P/dl/Vardiy_ShiftFlow_rapor.xlsx`, `/tmp/claude-0/review/shiftflow/P/dl/day2_rapor.xlsx`; `/tmp/claude-0/review/shiftflow/F/s4.py`, `/tmp/claude-0/review/shiftflow/F/s15.py`, `/tmp/claude-0/review/shiftflow/F/s17.py`.
Fix: Name the file with the data date (`ShiftFlow_rapor_2026-11-03.xlsx`) and add a title/footer with the period.

### M17 · Major · Daily user
Source: P C16, F C5
Claim: Filter "Tarih eşittir <date>" on a date-time column returns 0 rows because the time is included and there is no date-only comparison; the warning gives no reason.
Repro: sample flow → Vardiya verisi → + Adım ekle → Filtre → Tarih · eşittir · 03.11.2026 (or 2026-11-03) → Ekle. Or upload `/tmp/claude-0/review/shiftflow/F/data/clean_1sheet.xlsx` → Filtre Tarih eşittir 02.11.2026.
Look for: "7.Filtre: Tarih eşittir 03.11.2026 · 186 → 0 satır" ("Tarih içerir 03.11" gives 57). F: "75 → 0 satır · Filtre sonucunda hiç satır kalmadı. Koşulları kontrol edin." while 24 rows are dated 02.11.2026.
Evidence: `/tmp/claude-0/review/shiftflow/P/s/t5.out`, `/tmp/claude-0/review/shiftflow/P/s/f_Tari_eq.png`; `/tmp/claude-0/review/shiftflow/F/s11.py`.
Fix: Compare the calendar date for a date-only value; or say "Bu sütunda saat de var…"; offer "gün", "vardiya günü", "arasında" with a date picker.

### M18 · Major · Daily user
Source: F C3
Claim: Filter "Tarih büyük veya eşittir 2026-11-03" keeps all 75 rows, because the value is read as 11 March; "03.11.2026" keeps 51.
Repro: upload `/tmp/claude-0/review/shiftflow/F/data/clean_1sheet.xlsx` → + Adım ekle → Filtre → Tarih, büyük veya eşittir, `2026-11-03`.
Look for: step meta "75 satır · 8 sütun" (no reduction). With `03.11.2026`: "75 → 51 satır".
Evidence: `/tmp/claude-0/review/shiftflow/F/s11.py`.
Fix: Parse ISO dates as ISO and echo the parsed date in the step label ("≥ 03.11.2026"). (Possibly same parser as M3.)

### M19 · Major · Field expert
Source: P C17, F C6
Claim: The 02.11 night shift crosses midnight: 10 rows dated 02.11 (23:xx) and 57 dated 03.11 (00:02–06:59). The app has no shift-day concept, so any date filter cuts the night shift in two; "Tarih ≥ / içerir 03.11.2026" returns 57 rows, all Gece.
Repro: sample flow → Vardiya verisi → Filtre "Tarih büyük veya eşittir 03.11.2026"; or count Tarih date × Vardiya in the preview.
Look for: "186 → 57 satır", row 1 "03.11.2026 00:02 · Gece". Gece min 02.11 23:06, max 03.11 06:50.
Evidence: P M4 (groupby on the export), `/tmp/claude-0/review/shiftflow/P/s/t5.out`, `/tmp/claude-0/review/shiftflow/P/s/f_Tari_ge.png`; `/tmp/claude-0/review/shiftflow/F/s3_grid.tsv`.
Fix: Add a "Vardiya tarihi" derivation (00:00–06:59 Gece → previous day) and a period filter on it.

### M20 · Major · Field expert
Source: P C18
Claim: A pivot with rows = Tarih gives one row per timestamp (183 rows); no grouping by day, so a daily or shift-day pivot is impossible.
Repro: blank start → Vardiya verisi → + Adım ekle → Pivot → Satır Tarih, Sütun Vardiya, Değer Toplanan Adet → Oluştur.
Look for: "183 satır"; rows "02.11.2026 07:06 · — · — · 137 · 137"; Tarih header type becomes "abc".
Evidence: `/tmp/claude-0/review/shiftflow/P/s/t30.py` (A12).
Fix: "Tarih gruplaması: gün / vardiya günü / hafta" in pivot and grupla.

### M21 · Major · Daily user / Field expert
Source: P C20, F C51
Claim: Text matching rules are inconsistent. Filter "eşittir" ignores case ("Bölge eşittir A Blok" → 41 = 38 'A Blok' + 3 'a blok'; "Vardiya eşittir gece" → all 67 Gece; F: "Vardiya eşittir sabah" keeps Sabah/SABAH/sabah = 27). P saw the filter drop the 4 'A Blok ' (trailing space) rows; F saw lookup match " P002". Pivot and Grupla split case variants ("P001" 160 and "p001" 10 are separate rows). The same screen says variants are "Boşluk/harf farkı yüzünden ayrı değer sayılıyor".
Repro: sample flow → Vardiya verisi → Filtre Bölge eşittir "A Blok". Also `/tmp/claude-0/review/shiftflow/F/data/keys.xlsx` → Eşleştir → Pivot by Personel ID; `/tmp/claude-0/review/shiftflow/F/data/clean_1sheet.xlsx` → Filtre Vardiya eşittir sabah.
Look for: "186 → 41 satır" (exported: 'A Blok' 38, 'A Blok ' 4, 'a blok' 3); pivot rows `P001 | 160` and `p001 | 10`; filter 75 → 27.
Evidence: P M5, `/tmp/claude-0/review/shiftflow/P/s/t5.out`, `/tmp/claude-0/review/shiftflow/P/s/f_Bölg_eq.png`; `/tmp/claude-0/review/shiftflow/F/s11.py`, `/tmp/claude-0/review/shiftflow/F/s12.py`.
Fix: One rule everywhere (exact, or trim + case-fold) and state it in each step ("büyük/küçük harf fark etmez").

### M22 · Major · Chaos user (EN)
Source: P C22
Claim: In EN, filter "Toplanan Adet is greater than 1,000" keeps all 186 rows: "1,000" is read as 1.0, with no warning.
Repro: ?lang=en · sample flow → Vardiya verisi → + Add step → Filter → Toplanan Adet · is greater than · 1,000 → Add.
Look for: "Filter: Toplanan Adet is greater than 1,000 · 186 rows" (max value 160). TR "1.000" gives 0 rows.
Evidence: `/tmp/claude-0/review/shiftflow/P/s/t31.py` (A13).
Fix: Parse numbers by UI locale, or reject ambiguous separators.

### M23 · Major · Daily user (EN)
Source: P C23, F C41 (separator part)
Claim: English formula syntax with commas (`ROUND(x, 1)`, `IF(a>100,"B","K")`) is rejected; only ";" parses, although EN help says "English (ROUND, IF) ... Excel names both work".
Repro: ?lang=en · sample flow → Vardiya verisi → + Add step → Calculated column → `ROUND([Toplanan Adet]/[Süre (dk)]*60, 1)` (F: `ROUND([Toplanan Adet]/3, 1)`).
Look for: error "Formül anlaşılamadı, şu kısımda sorun var: ', 1)'…"; `ROUND(...; 1)` works.
Evidence: `/tmp/claude-0/review/shiftflow/P/s/t31.py` (A14), TR also `/tmp/claude-0/review/shiftflow/P/s/t19.py` X2, X8; `/tmp/claude-0/review/shiftflow/F/s17.py`.
Fix: Accept "," as argument separator in EN, or state "separate arguments with ;" in the help.

### M24 · Major · Daily user (EN)
Source: P C24, F C41 (translation part)
Claim: Engine error messages are Turkish in the English UI ("Formül anlaşılamadı, şu kısımda sorun var: ', 1)'. Sütun adlarını köşeli parantez içinde yazın...").
Repro: as M23.
Look for: Turkish text in `#modal-error` under an English dialog.
Evidence: `/tmp/claude-0/review/shiftflow/P/s/t31.py` (A14); `/tmp/claude-0/review/shiftflow/F/s17.py`.
Fix: Translate engine messages via i18n keys.

### M25 · Major · Daily user
Source: P C26, F C37
Claim: Calculated column name collision error "'…' adlı sütun zaten var. Başka bir ad seçin veya 'üzerine yaz'ı işaretleyin." refers to an "üzerine yaz" checkbox that the dialog does not have.
Repro: sample flow → Vardiya verisi → + Adım ekle → Hesaplanan sütun → name "Adet/Saat", formula 1 (F: name `Toplanan Adet`, formula `[Toplanan Adet]*1000`) → Ekle.
Look for: the error; dialog fields only `Yeni sütunun adı` (f_name) and `Formül` (f_formula).
Evidence: `/tmp/claude-0/review/shiftflow/P/s/t19.py`, `/tmp/claude-0/review/shiftflow/P/s/t20.py` (A16); `/tmp/claude-0/review/shiftflow/F/s22.py`, `/tmp/claude-0/review/shiftflow/F/s5.py`.
Fix: Add a "Var olan sütunun üzerine yaz" checkbox, or drop that half of the message.

### M26 · Major · Daily user
Source: P C27
Claim: Eşleştir blocks an existing column name ("'Ekip' adlı sütun zaten var. Farklı bir ad verin veya 'üzerine yaz'ı seçin.") but has no rename field and no overwrite option: dead end.
Repro: sample flow → "+ Dosya" `/tmp/claude-0/review/shiftflow/P/up/dup_lookup.csv` → Vardiya verisi → + Adım ekle → Eşleştir → table dup_lookup, key Personel ID, tick Ekip → Ekle.
Look for: the error; controls are Arama tablosu, two key selects, checkboxes, "Bulunamazsa yazılacak".
Evidence: `/tmp/claude-0/review/shiftflow/P/s/t29.py` (A17).
Fix: An "as" name per fetched column (JSON already has `"as"`) and an overwrite option.

### M27 · Major · Daily user
Source: P C28, F C32
Claim: In Eşleştir, "Bu tablodaki anahtar" defaults to "Tarih" though both tables have "Personel ID". Accepting defaults joins a date to an ID and every row comes back unmatched.
Repro: sample flow → Vardiya verisi → + Adım ekle → Eşleştir. (F: with defaults on `/tmp/claude-0/review/shiftflow/F/data/keys.xlsx`.)
Look for: `Bu tablodaki anahtar: Tarih`, `Arama tablosundaki anahtar: Personel ID` (defaults `['Personel listesi', 'Tarih', 'Personel ID']`); with defaults Ad Soyad "—" in all 9 rows.
Evidence: `/tmp/claude-0/review/shiftflow/P/s/t20.py` (A18); `/tmp/claude-0/review/shiftflow/F/s18.py`, `/tmp/claude-0/review/shiftflow/F/s19.py`.
Fix: Preselect a same-named column; warn when key types differ (date vs text).

### M28 · Major · Daily user
Source: P C30, F C28
Claim: Grupla allows one value column and one function with no output name (non-multiple `f_vcol`/`f_func`, no add button). The sample "Personel performansı" (Toplam Adet, Ort. Adet/Saat, Hatalı) cannot be rebuilt in the UI.
Repro: sample flow → Vardiya verisi → + Adım ekle → Grupla.
Look for: single "Hesaplanacak sütun" and single "Hesaplama"; `[false, false, []]` (multiple flags, buttons).
Evidence: `/tmp/claude-0/review/shiftflow/P/s/t20.py` (A20); `/tmp/claude-0/review/shiftflow/F/s22.py`, `/tmp/claude-0/review/shiftflow/F/s3.py`.
Fix: Repeatable "+ Hesaplama ekle" rows (column + function + output name).

### M29 · Major · Daily user
Source: P C32, F C40
Claim: Switching language (English/Türkçe) is a full page navigation to `?lang=en` that wipes datasets, steps and the loaded day without warning.
Repro: sample flow → (optionally "Yeni günün verisiyle çalıştır") → "English".
Look for: URL `/?lang=en`, landing hero with no datasets; localStorage has only `shiftflow_dil`.
Evidence: `/tmp/claude-0/review/shiftflow/P/s/t16.py` (A22), P probes.json D2; `/tmp/claude-0/review/shiftflow/F/s16_en.png`, `/tmp/claude-0/review/shiftflow/F/s16.py`.
Fix: Switch strings in place, or keep the flow in sessionStorage, or confirm first.

### M30 · Major · Daily user / First-time visitor
Source: P C33
Claim: Reloading loses the whole workflow without a beforeunload prompt; the hero says the flow is "saklar" and repeatable, the footer says "Sayfayı kapattığınızda silinir", and a downloaded flow cannot be reloaded (M6).
Repro: sample flow → add any step → F5.
Look for: no dialog event; only the landing after reload.
Evidence: `/tmp/claude-0/review/shiftflow/P/s/t24.py` (A23: no beforeunload, "after reload has ds: False").
Fix: beforeunload warning when steps exist, keep the flow in localStorage, reword hero ("bu oturum boyunca saklar").

### M31 · Major · Daily user (EN)
Source: P C34, F C42 (Excel part)
Claim: In EN the export still has Turkish system text: total row "Toplam", pivot "Genel Toplam", file names "ShiftFlow_rapor.xlsx"/"ShiftFlow_akis.json", flow name "Yeni iş akışı".
Repro: ?lang=en · sample flow → "Export to Excel" and "Download flow".
Look for: "Vardiya verisi" last row `('Toplam', ...)`; "Bölge özeti" `('Genel Toplam', 5247, ...)`; JSON `"name": "Yeni iş akışı"`.
Evidence: `/tmp/claude-0/review/shiftflow/P/dl/en_ShiftFlow_rapor.xlsx`, `/tmp/claude-0/review/shiftflow/P/dl/en_ShiftFlow_akis.json`; `/tmp/claude-0/review/shiftflow/F/s17.py`, `/tmp/claude-0/review/shiftflow/F/out_en.xlsx`.
Fix: Use the UI language for generated labels and file names.

### M32 · Major · Daily user
Source: F C13
Claim: An existing step cannot be edited: only "Kapat ↑ ↓ Sil"; double-click opens nothing. Changing a filter value or formula means delete and rebuild.
Repro: sample flow → Vardiya verisi → double-click "1.Filtre: Toplanan Adet büyüktür 0".
Look for: `#modal` stays hidden; `.step-tools` has toggle/up/down/del only.
Evidence: `/tmp/claude-0/review/shiftflow/F/s13.py` ("dblclick modal visible: False"), `/tmp/claude-0/review/shiftflow/F/s2.py`.
Fix: "Düzenle" button opening the step's modal with current parameters.

### M33 · Major · Daily user
Source: F C15
Claim: Date filters accept only absolute dates ("bugün" rejected), so a daily-reused flow has a hard-coded date.
Repro: upload `/tmp/claude-0/review/shiftflow/F/data/clean_1sheet.xlsx` → Filtre → Tarih ≥ `bugün`.
Look for: "'Tarih' bir tarih sütunu; 'bugün' tarih olarak anlaşılamadı (örn. 31.12.2026)."
Evidence: `/tmp/claude-0/review/shiftflow/F/s11.py`.
Fix: Relative values (bugün, dün, son vardiya, verinin son günü).

### M34 · Major · Daily user / First-time visitor
Source: F C16
Claim: "Yeni günün verisiyle çalıştır" always swaps in synthetic sample data even when the selected dataset is the user's own file, can be clicked endlessly ("Şu an: 08.11.2026 verisi" after 6 clicks), and there is no way to give the user's flow a new day's file.
Repro: blank start → "+ Dosya" `/tmp/claude-0/review/shiftflow/F/data/wms_1254.csv` (selected) → click "Yeni günün verisiyle çalıştır" 6×.
Look for: toast "03.11.2026 günün verisi yüklendi; aynı adımlar yeni veriyle yeniden çalıştı." while wms_1254 still shows 30 rows from 02.11/03.11; exported "Vardiya verisi" sheet dated 08–09.11.2026.
Evidence: `/tmp/claude-0/review/shiftflow/F/s15.py`, `/tmp/claude-0/review/shiftflow/F/out_own.xlsx`.
Fix: "Kaynağı yeni dosyayla değiştir" per source; label the demo button "Örnek: ertesi gün".

### M35 · Major · Designer
Source: F C17
Claim: At 1366x800 with only a source step, "+ Adım ekle" opens upward to y = −265 px; Filtre, Sırala, Metin temizle, Yazımı birleştir are above the viewport and unreachable.
Repro: 1366x800 · blank start → + Adım ekle.
Look for: `#add-menu` rect `[279, -265.25, 318, 560]` with scrollY 0; Playwright "element is outside of the viewport" for "Filtre".
Evidence: `/tmp/claude-0/review/shiftflow/F/s5_menu.png`, `/tmp/claude-0/review/shiftflow/F/s5_menu_full.png`, `/tmp/claude-0/review/shiftflow/F/s5.py`.
Fix: Open downward when no room above, or clamp top ≥ 8 px with max-height and internal scroll.

### M36 · Major · Accessibility user
Source: F C19
Claim: Steps cannot be reached or selected by keyboard: each `li.step` has tabIndex −1 and no button/role; previewing an intermediate step is mouse-only.
Repro: sample flow → Vardiya verisi → Tab through the steps panel.
Look for: `{tabindex:-1, role:null}`; Tab jumps from step tools to "+ Adım ekle".
Evidence: `/tmp/claude-0/review/shiftflow/F/s13.py`.
Fix: Step label as `<button aria-pressed>` (or li tabindex=0 + keys) and `aria-current` on the selected step.

### M37 · Major · Accessibility user
Source: P C44, F C20
Claim: Step dialogs (`role=dialog aria-modal=true`) do not keep focus inside, and closing with Escape does not return focus to "+ Adım ekle" (P: focus goes to `<body>` for all 11 dialogs; F: focus ends on a dataset `<li>`).
Repro: sample flow → Vardiya verisi → + Adım ekle → any item → Escape. F: + Adım ekle → Hesaplanan sütun → Tab ×25 → Escape.
Look for: `document.activeElement` = `<body>` after Escape; after 25 Tabs activeElement is `<li tabindex="0">` in the dataset list (outside the modal).
Evidence: `/tmp/claude-0/review/shiftflow/P/s/t20.py` (A20); `/tmp/claude-0/review/shiftflow/F/s14.py`.
Fix: Trap focus inside the modal while open; restore focus to the trigger on close.

### M38 · Major · Decision-maker
Source: F C27
Claim: Turning off the lookup step ("Kapat" on "2.Eşleştir") removes Ad Soyad/Ekip from Vardiya verisi, yet "Personel performansı", grouped by those columns, still shows ✓ with 19 named rows and exports them.
Repro: sample flow → Vardiya verisi → "Kapat" on step 2 → "Personel performansı" → "Excel'e aktar".
Look for: step 2 "(kapalı) … 186 satır · 8 sütun"; Personel performansı "✓ Grupla: Ad Soyad, Ekip → … 186 → 19 satır"; sheet rows "Ayşe Kaya | Toplama 1 | 864 …".
Evidence: `/tmp/claude-0/review/shiftflow/F/s20.py`, `/tmp/claude-0/review/shiftflow/F/s20_toggle.png`, `/tmp/claude-0/review/shiftflow/F/out_toggle.xlsx`.
Fix: Recompute dependent datasets after upstream changes and show an error ("Ad Soyad sütunu yok").

### M39 · Major · First-time visitor
Source: F C39
Claim: Once the work area is open, the top "Örnek akışı kur" button does nothing (also with in-page `el.click()`): no flow, no confirmation, no message.
Repro: blank start → click "Örnek akışı kur".
Look for: `#ds-list` stays "Vardiya verisi, Personel listesi"; no toast.
Evidence: `/tmp/claude-0/review/shiftflow/F/s15.py`, `/tmp/claude-0/review/shiftflow/F/s14_redemo.png`.
Fix: Confirm "Mevcut çalışma silinsin mi?" and load the demo, or hide/disable welcome buttons in the work view.

## Minors

### M40 · Minor · Designer / Decision-maker
Source: P C11, F C11
Claim: The lookup sheet "Personel listesi" in the export ends with a "Toplam" row with no values.
Repro: sample flow → "Excel'e aktar" → sheet "Personel listesi", row 20.
Look for: `('Toplam', None, None)`.
Evidence: `/tmp/claude-0/review/shiftflow/P/dl/Vardiy_ShiftFlow_rapor.xlsx`; `/tmp/claude-0/review/shiftflow/F/out_export1_ShiftFlow_rapor.xlsx`.
Fix: Write a total row only when at least one summable numeric column exists.

### M41 · Minor · Field expert
Source: P C19, F C30
Claim: Pivot shift columns are sorted alphabetically (Akşam, Gece, Sabah) instead of shift order (Sabah, Akşam, Gece), on screen and in Excel.
Repro: sample flow → Bölge özeti.
Look for: header "Bölge | Akşam | Gece | Sabah | Genel Toplam".
Evidence: `/tmp/claude-0/review/shiftflow/P/s/flow1.png`; `/tmp/claude-0/review/shiftflow/F/s1_demo.png`.
Fix: Order by first appearance or known shift order, or let the user set it.

### M42 · Minor · Field expert
Source: F C31
Claim: Pivot rows are sorted by code point: "a blok" comes after "Yüksek Raf".
Repro: sample flow → Bölge özeti (before Düzelt).
Look for: rows 5–6 `Yüksek Raf`, `a blok`.
Evidence: `/tmp/claude-0/review/shiftflow/F/s1_demo.png`.
Fix: Turkish locale collation (case-insensitive, tr).

### M43 · Minor · Designer
Source: P C21
Claim: The spelling warning on a filter step says "7. adım bunları ayrı gruplar olarak hesaplar", but a filter does not group.
Repro: as M21 (Filtre Bölge eşittir "A Blok").
Look for: banner "7. adım bunları ayrı gruplar olarak hesaplar."
Evidence: `/tmp/claude-0/review/shiftflow/P/s/t5.out`, `/tmp/claude-0/review/shiftflow/P/s/f_Bölg_eq.png`.
Fix: Filter-specific copy ("Bu filtre 'A Blok ' yazılışını kaçırıyor (4 satır)").

### M44 · Minor · Designer / Field expert
Source: P C25, F C34
Claim: YIL([Tarih]) / YEAR([Tarih]) shows "2.026" with a thousands separator (TR and EN).
Repro: sample flow → Vardiya verisi → Hesaplanan sütun, name X9, `YIL([Tarih])` (or on `/tmp/claude-0/review/shiftflow/F/data/clean_1sheet.xlsx`).
Look for: values "2.026".
Evidence: `/tmp/claude-0/review/shiftflow/P/s/t19.py`, `/tmp/claude-0/review/shiftflow/P/s/t31.py` (A15); `/tmp/claude-0/review/shiftflow/F/s10.py` [7].
Fix: Return YIL/AY/GÜN as integers without grouping.

### M45 · Minor · Daily user
Source: P C29
Claim: Pivot and Grupla default to value column "Tarih" with "Toplam", so submitting defaults fails; the error says "'Adet' seçin", where "Adet" is an aggregation easily confused with the columns "Toplanan Adet"/"Hatalı Adet".
Repro: sample flow → Vardiya verisi → + Adım ekle → Pivot → Oluştur.
Look for: "'Tarih' sütununda sayı olmayan 186 değer var; toplam hesaplanamaz. 'Adet' seçin veya önce tip dönüştürün."
Evidence: `/tmp/claude-0/review/shiftflow/P/s/t21.py` (A19).
Fix: Default to the first numeric column; rename the aggregation "Satır sayısı".

### M46 · Minor · Designer / Daily user
Source: P C31, F C50
Claim: The duplicate-key warning in Eşleştir shows the key in lower case ("örn. p004") while the data has "P004".
Repro: blank start → upload `/tmp/claude-0/review/shiftflow/P/up/dup_lookup.csv` → Vardiya verisi → Eşleştir dup_lookup on Personel ID, Ad Soyad. Or `/tmp/claude-0/review/shiftflow/F/data/keys.xlsx` + `/tmp/claude-0/review/shiftflow/F/data/pers2.xlsx` → keys → Eşleştir Personel ID ↔ Personel ID.
Look for: "Arama tablosunda 1 anahtar birden çok kez geçiyor (örn. p004)".
Evidence: `/tmp/claude-0/review/shiftflow/P/s/t30.py` (A21); `/tmp/claude-0/review/shiftflow/F/s12.py`, `/tmp/claude-0/review/shiftflow/F/s12_lookup.png`.
Fix: Show the original spelling.

### M47 · Minor · Daily user (EN)
Source: P C35
Claim: The English preview uses Turkish number formatting (1.035, 122,7, 7,14) and the pivot label "Genel Toplam".
Repro: ?lang=en · sample flow → Bölge özeti; Vardiya verisi.
Look for: "Genel Toplam 5.247 6.061 4.716 16.024"; "122,7".
Evidence: `/tmp/claude-0/review/shiftflow/P/s/t17.py` (A24), `/tmp/claude-0/review/shiftflow/P/s/en_flow.png`.
Fix: en-US formatting in EN ("1,035", "122.7") and "Grand Total".

### M48 · Minor · Designer (EN)
Source: P C36, F C42 (pluralisation part)
Claim: Pluralisation error: "Validation: 'Hata %' 0 – 10 range: 1 rows outside (row 175)".
Repro: ?lang=en · sample flow → Vardiya verisi, step 6.
Look for: "1 rows outside".
Evidence: P A24 (`/tmp/claude-0/review/shiftflow/P/s/t17.py`); `/tmp/claude-0/review/shiftflow/F/s17.py`.
Fix: "1 row outside".

### M49 · Minor · Designer (EN)
Source: P C37, F C42 (step-label part)
Claim: The EN sample flow uses Turkish function names and mixed-language step labels ("EĞER(Adet/Saat is greater than or equal to 90; "Hedefte"; "Hedef altı")", "YUVARLA(...)") while EN help shows ROUND.
Repro: ?lang=en · sample flow → Vardiya verisi.
Look for: step 3 and step 5 labels.
Evidence: P A24, `/tmp/claude-0/review/shiftflow/P/s/en_desk_steps.png`; `/tmp/claude-0/review/shiftflow/F/s17.py`, `/tmp/claude-0/review/shiftflow/F/s17_en_flow.png`.
Fix: Build the EN sample with ROUND/IF, or render function names in the UI language.

### M50 · Minor · Daily user
Source: P C38
Claim: TR calculated-column help says only "; ile ayrılan Türkçe fonksiyonlar" and lists only Turkish names; EN help says both work (and ROUND works in TR).
Repro: TR sample flow → + Adım ekle → Hesaplanan sütun; compare EN.
Look for: TR "Fonksiyonlar: YUVARLA, EĞER, VE, YADA..." vs EN "(Turkish Excel names work too)".
Evidence: P A16, A14 (`/tmp/claude-0/review/shiftflow/P/s/t19.py`, `/tmp/claude-0/review/shiftflow/P/s/t31.py`).
Fix: TR: "İngilizce adlar (ROUND, IF) da çalışır."

### M51 · Minor · Chaos user
Source: P C39
Claim: Double-clicking "Yeni günün verisiyle çalıştır" advances two days (03.11 → 05.11), with no busy state and no way to step back.
Repro: sample flow → "Yeni günün verisiyle çalıştır" once ("Şu an: 03.11.2026 verisi") → click twice quickly.
Look for: "Şu an: 05.11.2026 verisi".
Evidence: `/tmp/claude-0/review/shiftflow/P/s/t7.py` ("AFTER DOUBLE"), explore walk steps 4–5.
Fix: Disable the button while running; add a day selector.

### M52 · Minor · First-time visitor
Source: P C40
Claim: The initial sample data shows no date label; "Şu an: … verisi" appears only after the first "Yeni günün verisiyle çalıştır", so the period of the first report is never stated.
Repro: sample flow → read the Tekrarlanabilirlik card.
Look for: no "Şu an:" before the click; after: "Şu an: 03.11.2026 verisi".
Evidence: P A2/A25 (`/tmp/claude-0/review/shiftflow/P/s/t7.py`).
Fix: Show "Şu an: 02.11.2026 verisi" from the start.

### M53 · Minor · Field expert
Source: F C55
Claim: After one "Yeni günün verisiyle çalıştır" the panel says "Şu an: 03.11.2026 verisi", though the starting data already had 57 rows dated 03.11 (night shift) and the new data contains 04.11 night rows.
Repro: sample flow → "Yeni günün verisiyle çalıştır".
Look for: `#day-info` "Şu an: 03.11.2026 verisi".
Evidence: `/tmp/claude-0/review/shiftflow/F/s4.py`, `/tmp/claude-0/review/shiftflow/F/s3_grid.tsv`, `/tmp/claude-0/review/shiftflow/F/s4_nextday.png`.
Fix: Label by shift day ("03.11.2026 vardiya günü, 07:00 → 07:00").

### M54 · Minor · Daily user
Source: P C41
Claim: "+ Örnek veri" (reads as "add sample data") replaces everything after a native confirm "Mevcut veri ve adımlar silinir. Devam edilsin mi?", removing the pivot, the group and uploaded datasets.
Repro: sample flow → "+ Örnek veri" → accept.
Look for: dataset list becomes "Vardiya verisi Kaynak, Personel listesi Kaynak".
Evidence: `/tmp/claude-0/review/shiftflow/P/s/t24.py` (A26), `/tmp/claude-0/review/shiftflow/P/s/plusornek.png`.
Fix: Rename "Örnek veriye sıfırla", or add sample tables without deleting.

### M55 · Minor · Accessibility user
Source: P C42
Claim: Dataset delete buttons are named only "Sil" (aria-label), same as the step "Sil" button, without the dataset name.
Repro: sample flow → read accessibility names.
Look for: `<button class="link-btn" aria-label="Sil" data-del="Bölge özeti" title="Veri kümesini sil">✕</button>` (Playwright strict mode resolved "Sil" to 3 elements).
Evidence: P A27.
Fix: aria-label="'Bölge özeti' veri kümesini sil".

### M56 · Minor · Accessibility user
Source: P C43, F C25
Claim: The dataset ✕ delete targets are 18×21 px, below 24×24.
Repro: 390px (F: 390x844) · sample flow.
Look for: small targets "✕ 18x21" ×2.
Evidence: `/tmp/claude-0/review/shiftflow/P/s/t18.py` (A28); `/tmp/claude-0/review/shiftflow/F/s16.py`.
Fix: At least 24×24 (44×44 on touch).

### M57 · Minor · Accessibility user
Source: P C45
Claim: The selected dataset is marked only by `class="active"` on a role-less `<li tabindex=0>` (no aria-selected/aria-current); after Enter selects it, focus drops to `<body>`.
Repro: sample flow → focus the first dataset row → Enter.
Look for: `<li class="active" tabindex="0">`; focus after Enter = `<body>`.
Evidence: `/tmp/claude-0/review/shiftflow/P/s/t33.py` (A29).
Fix: `<button aria-current="true">` inside the li; keep focus after re-render.

### M58 · Minor · Accessibility user
Source: F C21
Claim: `#notice` (warnings and "Excel dosyası oluşturulmadı. Doğrulama başarısız…") has no role or aria-live, so screen readers do not announce it.
Repro: sample flow → Bölge özeti (notice appears) → inspect `#notice`.
Look for: `<div id="notice"><div class="notice warn">…` with no role/aria-live.
Evidence: `/tmp/claude-0/review/shiftflow/F/s21.py`.
Fix: `role="alert"` for blocking errors, `aria-live="polite"` for warnings.

### M59 · Minor · Accessibility user
Source: F C22
Claim: Step status (✓ / ! / –) is only in an `aria-hidden="true"` icon with no text equivalent.
Repro: sample flow → inspect `#step-list li .step-icon`.
Look for: `<span class="step-icon st-warn" aria-hidden="true">!</span>`.
Evidence: `/tmp/claude-0/review/shiftflow/F/s21.py`.
Fix: Visually hidden text ("Uyarı", "Tamam", "Kapalı").

### M60 · Minor · Accessibility user
Source: F C23
Claim: Column headers run name and type badge together ("Personel IDabc", "Tarihtarih", "Toplanan Adet123"); the table has no caption or th scope.
Repro: any preview → inspect `#grid thead th`.
Look for: `<th>Personel ID<span class="type">abc</span></th>`; no `caption`, no `scope`.
Evidence: `/tmp/claude-0/review/shiftflow/F/s14.py`, `/tmp/claude-0/review/shiftflow/F/s2.py`.
Fix: Type in a visually-hidden ", metin" span or aria-describedby; add `<caption>` and `scope="col"`.

### M61 · Minor · Accessibility user
Source: F C24
Claim: Warning text in the selected step (`.step-msg.warn`, 12 px) has contrast 4.43:1 (rgb(154,98,0) on rgb(232,240,250)), below 4.5:1.
Repro: sample flow → Bölge özeti (selected step).
Look for: computed colours as above.
Evidence: `/tmp/claude-0/review/shiftflow/F/s21.py`.
Fix: Darken to ≈ #85540a or lighten the selected-step background.

### M62 · Minor · Chaos user
Source: P C46
Claim: A 200-character dataset name (Grupla "Yeni veri kümesinin adı") makes the page scroll horizontally at 1350px (scrollWidth 2420).
Repro: sample flow → Vardiya verisi → + Adım ekle → Grupla → name "Ç"×200, group Bölge, Toplanan Adet Toplam → Oluştur.
Look for: `document.documentElement.scrollWidth` = 2420 vs innerWidth 1350.
Evidence: `/tmp/claude-0/review/shiftflow/P/s/t32.py` (A30), `/tmp/claude-0/review/shiftflow/P/s/longname.png`.
Fix: Limit length and break/ellipsize everywhere.

### M63 · Minor · Daily user (phone)
Source: P C47
Claim: At 390px the preview table (518px wide) is clipped inside its card; "Genel Toplam" is fully hidden with no scroll hint.
Repro: 390px · sample flow → Bölge özeti preview.
Look for: columns end at "Sabah 70…"; table right edge 518.
Evidence: `/tmp/claude-0/review/shiftflow/P/s/m_tr_1.png`, P A28.
Fix: Scroll shadow/hint, or pin first column and show "→ 2 sütun daha".

### M64 · Minor · Daily user (phone) / Designer
Source: P C48, F C49
Claim: At 390px the toast "Örnek akış kuruldu: … Uyarıya bakın ↑" covers the pivot step mid-screen, points up although the warning is below it, and stays over the "Hesaplanan sütun" dialog seconds later.
Repro: 390px (F: 390x844) · sample flow; then + Adım ekle → Hesaplanan sütun.
Look for: toast over step 1's text; yellow notice further down; toast still visible under the modal.
Evidence: `/tmp/claude-0/review/shiftflow/P/s/m_tr_1.png`, `/tmp/claude-0/review/shiftflow/P/s/m_tr_calc.png`, `/tmp/claude-0/review/shiftflow/P/s/m_en_calc.png`; `/tmp/claude-0/review/shiftflow/F/s16_mobile_demo.png`.
Fix: Dock toasts at the bottom with a timeout, hide when a modal opens, no direction arrow.

### M65 · Minor · Daily user
Source: P C49, F C36
Claim: The guard message for a delete/reorder that breaks later steps, and for a formula column-name typo, says "Rapor biçimi değişmiş olabilir; sütun adının yeni dosyada farklı yazılıp yazılmadığını kontrol edin" though no new file was loaded. It also repeats the step description twice and appears in the preview panel far from the clicked control.
Repro: sample flow → Vardiya verisi → select "2.Eşleştir" → Sil; or "3.Hesapla" → ↓ twice; or move "Koşullu: Durum" above "Hesapla: Adet/Saat" with ↑; or Hesaplanan sütun `[toplanan adet]*2`.
Look for: "Değişiklik uygulanmadı. Bu değişiklik 'Personel performansı' veri kümesini bozuyor: … Sütun bulunamadı …: 'Ad Soyad', 'Ekip'. Rapor biçimi değişmiş olabilir…" in `#notice` / `#modal-error`.
Evidence: `/tmp/claude-0/review/shiftflow/P/s/t28.py`, `/tmp/claude-0/review/shiftflow/P/s/t32.py` (A31), `/tmp/claude-0/review/shiftflow/P/s/del_lookup.png`; `/tmp/claude-0/review/shiftflow/F/s10.py` [18], `/tmp/claude-0/review/shiftflow/F/s19.py`, `/tmp/claude-0/review/shiftflow/F/s19_moved.png`.
Fix: Context-specific text ("Bu adım silinemez: 'Personel performansı' Ad Soyad ve Ekip sütunlarını kullanıyor…", "…o sütunu üreten adımdan önceye taşınamaz").

### M66 · Minor · Daily user
Source: P C50
Claim: A newly added 7th step falls below the scrolled step list (scrollHeight 731 > clientHeight 640, scrollTop 0), so the user does not see it.
Repro: 1350x900 · sample flow → Vardiya verisi → + Adım ekle → Tekrarları kaldır → Ekle.
Look for: `step-list sh=731 ch=640 st=0`.
Evidence: `/tmp/claude-0/review/shiftflow/P/s/t22.py` (A32), `/tmp/claude-0/review/shiftflow/P/s/stop.png`.
Fix: scrollIntoView the new step.

### M67 · Minor · Daily user
Source: P C51
Claim: Creating a summary named like an existing one ("Bölge özeti") silently creates "Bölge özeti 2"; "bölge özeti " (case/space variant) is accepted as a separate dataset.
Repro: sample flow → Vardiya verisi → Grupla named "Bölge özeti" → Oluştur; again with "bölge özeti ".
Look for: "Bölge özeti 2 Grupla", "bölge özeti Grupla"; no message.
Evidence: P A30 (`/tmp/claude-0/review/shiftflow/P/s/t32.py`).
Fix: Warn on collision; trim and case-fold when comparing.

### M68 · Minor · Designer
Source: P C52, F C43
Claim: For pivot/grupla datasets the preview title reads "Önizleme — başlangıç" (start) while it shows the finished summary.
Repro: sample flow (lands on Bölge özeti).
Look for: `#preview-title` "Önizleme — başlangıç · 7 satır" above the pivot.
Evidence: `/tmp/claude-0/review/shiftflow/P/s/flow1.png`; `/tmp/claude-0/review/shiftflow/F/s1_demo.png`.
Fix: "Önizleme — özet/pivot sonucu".

### M69 · Minor · First-time visitor
Source: P C53
Claim: Dataset badge "Kaynak · 6" has no unit; 6 is the number of steps.
Repro: sample flow → dataset list.
Look for: "Kaynak · 6" (→ "· 7" after adding a step).
Evidence: `/tmp/claude-0/review/shiftflow/P/s/flow1.png`.
Fix: "Kaynak · 6 adım".

### M70 · Minor · Daily user
Source: P C54, F C54
Claim: Validation failures are reported by preview row number ("satır 175") instead of a business key; in the exported Excel the same row is 176, so numbers do not match.
Repro: sample flow → Vardiya verisi → step 6 → export → find Hata % 13,04.
Look for: "Doğrulama: 'Hata %' 0 – 10 aralığında: 1 satır dışında (satır 175)"; row = SP-50178, P010, 23 adet / 3 hatalı; Excel row 176.
Evidence: P M6 (pandas index 174); `/tmp/claude-0/review/shiftflow/F/s3_grid.tsv` line 175.
Fix: Report Sipariş No (or the Excel row) and make the message jump to the row.

### M71 · Minor · Daily user
Source: P C55
Claim: After "Düzelt (yazımı birleştir)" the toast says "Önüne 'Yazımı birleştir' adımı eklendi", but the step is added as step 7 of Vardiya verisi, which the toast does not name; Bölge özeti shows no new step.
Repro: sample flow → "Düzelt (yazımı birleştir)".
Look for: Bölge özeti steps unchanged (Pivot only); Vardiya verisi "7.Yazımı birleştir (boşluk/harf): Bölge". (Arithmetic after fix checks: A Blok 1.318 = 1.035+283, 1.786 = 1.592+194, 903 = 704+160+39, 4.007.)
Evidence: `/tmp/claude-0/review/shiftflow/P/s/t23.py` (A33); `/tmp/claude-0/review/shiftflow/F/s4_fixed.png`.
Fix: "'Vardiya verisi' akışına 7. adım olarak 'Yazımı birleştir' eklendi."

### M72 · Minor · Daily user
Source: F C29
Claim: Filtre offers one condition only, no add-condition or AND/OR, although the saved flow has `conditions[]` and `mode`.
Repro: + Adım ekle → Filtre.
Look for: no buttons in `#modal-body`; JSON `"conditions":[…],"mode":"and"`.
Evidence: `/tmp/claude-0/review/shiftflow/F/s22.py`, `/tmp/claude-0/review/shiftflow/F/out_ShiftFlow_akis.json`.
Fix: Condition rows with ve/veya toggle; "arasında" for date ranges.

### M73 · Minor · Field expert
Source: F C33
Claim: `TOPLA([Toplanan Adet])` returns each row's own value, not the column total Turkish Excel users expect.
Repro: upload `/tmp/claude-0/review/shiftflow/F/data/clean_1sheet.xlsx` → Hesaplanan sütun `TOPLA([Toplanan Adet])`.
Look for: `['19','195','11','1.250',…]`.
Evidence: `/tmp/claude-0/review/shiftflow/F/s10.py` [11].
Fix: Aggregate over a column reference, or reject with a pointer to Grupla.

### M74 · Minor · Field expert
Source: F C35
Claim: Excel percent operator unsupported: `[Toplanan Adet]*10%` → "Formül anlaşılamadı, şu kısımda sorun var: '%'".
Repro: Hesaplanan sütun with that formula.
Look for: modal error text.
Evidence: `/tmp/claude-0/review/shiftflow/F/s10.py` [32].
Fix: Support postfix % as /100.

### M75 · Minor · Daily user
Source: F C38
Claim: Doğrula "Değer aralığında olsun" accepts En az 10 / En çok 5 and flags all 189 rows.
Repro: blank start → Doğrula → Değer aralığında, Süre (dk), 10 / 5.
Look for: "'Süre (dk)' 10 – 5 aralığında: 189 satır dışında".
Evidence: `/tmp/claude-0/review/shiftflow/F/s22.py`.
Fix: Check min ≤ max in the form.

### M76 · Minor · Daily user
Source: F C44
Claim: In a date-time column a midnight value is shown without its time ("03.11.2026") while other rows show "dd.mm.yyyy hh:mm".
Repro: upload `/tmp/claude-0/review/shiftflow/F/data/keys.xlsx`.
Look for: row 2 `03.11.2026` between `02.11.2026 23:00` and `03.11.2026 01:00`.
Evidence: `/tmp/claude-0/review/shiftflow/F/s12.py`.
Fix: One format per column.

### M77 · Minor · Decision-maker / Excel
Source: F C46
Claim: Export number formats ignore the chosen rounding: YUVARLA(…;3) values show 2 decimals (0,409 → "0,41"); unrounded group averages are stored (120.4625, 128.7428571428572).
Repro: `/tmp/claude-0/review/shiftflow/F/data/wms_1254.csv` → Hesaplanan `YUVARLA([Ağırlık (kg)]/[Toplanan Adet];3)` → Excel'e aktar; sample flow export, sheet "Personel performansı".
Look for: 0.409 with `#,##0.00`; D3 = 120.4625.
Evidence: `/tmp/claude-0/review/shiftflow/F/out_own.xlsx`, `/tmp/claude-0/review/shiftflow/F/out_export1_ShiftFlow_rapor.xlsx`.
Fix: Number format from YUVARLA digits; round averages for display.

### M78 · Minor · First-time visitor
Source: F C48
Claim: On first open a full-screen loader replaces the welcome content for ~15 s, so the visitor cannot read what the product does; hidden `#lazy-note` says the engine loads "İlk işlemde".
Repro: fresh page at 1366x800.
Look for: only "Hesaplama motoru yükleniyor"; loader hidden after 15.5 s.
Evidence: `/tmp/claude-0/review/shiftflow/F/s1_welcome.png`, `/tmp/claude-0/review/shiftflow/F/s21.py`.
Fix: Show the welcome text and load in the background, or on first action as the note says.

### M79 · Minor · Designer
Source: F C52
Claim: A pivot with no column field is labelled "Pivot: satır [Personel ID], sütun [], …".
Repro: `/tmp/claude-0/review/shiftflow/F/data/keys.xlsx` → Pivot, Sütun alanı "(yok)".
Look for: "sütun []".
Evidence: `/tmp/claude-0/review/shiftflow/F/s12.py`.
Fix: Omit the "sütun" part when empty.

### M80 · Minor · Daily user
Source: F C53
Claim: A formula pasted with a leading "=" is accepted, but the step label shows "C19 = =YUVARLA(…)".
Repro: Hesaplanan sütun `=YUVARLA([Toplanan Adet];0)`.
Look for: the double "=" in the step label.
Evidence: `/tmp/claude-0/review/shiftflow/F/s10.py` [19].
Fix: Strip a leading "=" on save.

---

Reviewers' "checked, nothing found" notes (P): pivot totals reconcile (5.247/6.061/4.716 = 16.024 = Σ Toplam Adet); Adet/Saat matches Excel ROUND half-up; Durum ≥90 correct on every row; "Raporu durdur" validation blocks the export with a clear message; divide-by-zero warning works; undo/redo works; empty-name/empty-group errors clear; unknown column, trailing operator, non-numeric filter value give specific errors; explore: 0 unnamed controls, 0 overflow at start, 0 console errors. (F) 120 000-row CSV loads in ~3.4 s, preview capped at 200 rows, pivot ~1.7 s.

## Hypotheses
- H1 (P): The 90 adet/saat target applies to every team (Toplama 1/2, Paketleme); real targets differ by process and unit. Does the real WMS report carry a target per process?
- H2 (P): Is "Süre (dk)" pure picking time or does it include walking, waiting, breaks? The productivity number depends on it.
- H3 (P): Unmatched IDs (P019/P020) usually mean new hires/temps missing from the HR list; should they go to a separate "Listeye eklenecek" output? (related M10)
- H4 (P): Is the report day a shift-day (07:00–06:59)? No screen states the convention. (related M19, M53)
- H5 (P): What should "Yeni günün verisiyle çalıştır" do for an uploaded file? Could the demo show "replace the source file, keep the steps"? (F confirmed the current behaviour as M34)
- H6 (P): Hata % per order (23 adet / 3 hata = 13,04 %) creates validation noise; error rate is usually judged per person per shift.
- H7 (P): The export is likely e-mailed to shift leads; without the period in file name/sheet (M16) recipients cannot tell days apart.
- H8 (P): The open add-step menu at narrow widths appears to cover left-panel buttons ("intercepts pointer events" on "+ Örnek veri" / "Yeni günün verisiyle çalıştır", explore steps 11–12). Not confirmed visually. (possibly related M35)
- H9 (P, F): TR filter value "1.5" is probably read as 15 (thousands dot, since "1.000" → 1000), a silent change for dot decimals. Not tested / data could not tell.
- H10 (F): No "Sütun yeniden adlandır", "Tür değiştir (metin→sayı)", "Böl/Ayır" or "Birleştir (append days)" steps in the 12-item menu; WMS exports often need these.
- H11 (F): New steps seem to be inserted after the currently selected step, not at the end (a Doğrula added after selecting step 1 changed numbering). Not isolated.
- H12 (F): "Excel'e aktar" always exports every dataset (raw lookup list included); a manager probably wants only summaries. No sheet choice.
- H13 (F): The "Veri tarayıcınızdan çıkmaz" claim was not network-audited (no request capture during upload).
- H14 (F): Decimal comma in EN mode ("122,7") may confuse English users; may be intentional for Turkish data. (P reported this as candidate M47)
