# Verdicts: ShiftFlow multi-lens review (independent verifier)

Browser: Playwright Chromium, locale tr-TR, 1350x900 unless noted, fresh context per scenario. The app was not read; I checked only what the running app at http://127.0.0.1:8000/ shows, plus DOM/AX facts and my own openpyxl reads of the exports. Scripts and outputs are in `/tmp/claude-0/review/shiftflow/V/` (a1–a6, u1–u4, k1, l1, l2 `.py`, plus `u1.out`…`l1.out`, screenshots `*.png`, downloads `e1.xlsx`, `e_day2.xlsx`, `e_toggle.xlsx`, `en.xlsx`, `en.json`, `f1.json`, `own.xlsx`, `m34.xlsx`).

| ID | Verdict | Corrected claim (if Partly) / what you saw | Evidence |
|---|---|---|---|
| M1 | Reproduced | | V1 k1.py: after focus on "Örnek veriyle boş başla", Tab×3 / Shift+Tab×2 / 30 Tabs / ArrowDown all leave activeElement on `LI:Vardiya verisi Kaynak · 6` |
| M2 | Not reproduced | All three two-sheet files loaded the first sheet, with toast "'c_twosheets' yüklendi…" (1 satır · 2 sütun), "'clean' yüklendi" (75 satır · 8 sütun), "'personel_2sheet' yüklendi" (6 satır). Same result through "+ Dosya". No sheet picker (see Seen while verifying) | V2 u1.out, u2.out "B twosheets", u1_c_twosheets.xlsx.png |
| M3 | Reproduced | | V3 u1.out: wms_1254.csv and wms_bom.csv row 7 show `11.02.2026 09:15` / `11.02.2026` (raw CSV: `2026-11-02 09:15`), other rows 02.11.2026. No warning. Export own.xlsx A8 = `2026-02-11 09:15` |
| M4 | Reproduced | Detail: the inputs report tabIndex 0, but `hidden` makes them unfocusable. On the landing page Tab goes "Örnek veriyle boş başla" → `<body>` → wraps to "Hakkında" | V4 k1.py "file input", "LANDING tabs" |
| M5 | Partly | (a) empty.csv via "Kendi dosyanı yükle": nothing happens (no work view, toast, notice or console error). But the corrupt notexcel.xlsx does give an error: "Değişiklik uygulanmadı. Excel dosyası açılamadı: notexcel.xlsx. Dosya bozuk, parola korumalı… File is not a zip file". (b) empty.csv via "+ Dosya" → "Yapıştırılan içerik boş."; headeronly.csv loads as "0 satır · 3 sütun" with ✓ and the "yüklendi" toast | V5 u1.out (empty.csv, notexcel.xlsx), u2.out "B empty.csv", "B headeronly" |
| M6 | Partly | The flow JSON cannot be loaded back: both inputs have `accept=".csv,.txt,.xlsx,.xlsm"`, the dataset list stays the same, and no open/load-flow control exists. It is not silent, though: the notice shows "Değişiklik uygulanmadı. Desteklenmeyen dosya türü: .json. Excel (.xlsx) veya CSV seçin." | V6 u4.out "M6" |
| M7 | Reproduced | | V7 u1.out: a_title header "WMS Toplama Raporu 03.11.2026 abc · Sütun 2 · Sütun 3", row 1 "Tarih \| Vardiya \| Adet". wms_export header "WMS Toplama Raporu - Depo İstanbul", row 2 = header names, row 75 "TOPLAM". Menu has 12 items, none to skip rows or set the header (u2.out) |
| M8 | Reproduced | | V8 u1.out: b_mixed "Tarihabc" (one junk value in row 7); P/up/clean.xlsx "Tarihtarih"; step 0 shows ✓ with no message |
| M9 | Reproduced | | V9 screen: Ayşe 121,76, Selin 89,28, Kerem 108,02, Deniz 103,54, Gizem 127,32, Listede yok 108,31. My recompute from e1.xlsx: 864/468×60=110,77; 408/292×60=83,84; 404/247×60=98,14; 659/405×60=97,63; 811/442×60=110,09; 1751/1009×60=104,12. The screen values equal the plain means of the rounded per-row rates |
| M10 | Reproduced | | V10 grid row 12 "Listede yok \| Listede yok \| 1.751 \| 108,31 \| 26". e1.xlsx: P019 13 rows + P020 8 rows (1068+683=1751). Step 2 warning "21 satırın karşılığı… (örn. P020, P019)" |
| M11 | Reproduced | | V11 e1.xlsx Vardiya verisi row 188: K `=SUBTOTAL(109,K2:K187)` (ΣK=21.597,7), L empty. User flow own.xlsx: H `=SUBTOTAL(109,H2:H31)` on Kg/Adet |
| M12 | Reproduced | | V12 e1.xlsx "Bölge özeti" auto_filter A1:E8, row 8 "Genel Toplam". Detail sheet A1:M187 |
| M13 | Reproduced | | V13 e1.xlsx rows `('A Blok ',283,None,160,443)`, `('a blok',None,194,39,233)`; no warning text in any sheet |
| M14 | Reproduced | | V14 a3.py: after "Bu adım için sorma" icon `st-ok ✓`, "186 → 7 satır", #notice '', rows "A Blok", "A Blok·", "a blok" and Genel Toplam 16.024 unchanged |
| M15 | Reproduced | | V15 e1.xlsx and e_day2.xlsx: cf 0, sheets = the 4 datasets only; day-2 rows 27 (11,11) and 167 (10,71) have fill 00000000. No run/source/warnings info |
| M16 | Reproduced | | V16 suggested_filename "ShiftFlow_rapor.xlsx" for day 1, day 2 (a4) and EN (a6); row 1 = column headers on every sheet |
| M17 | Reproduced | | V17 a2: "Tarih eşittir 03.11.2026" and "2026-11-03" → "186 → 0 satır · Filtre sonucunda hiç satır kalmadı. Koşulları kontrol edin."; "içerir 03.11" → 57. clean_1sheet "eşittir 02.11.2026" → "75 → 0 satır" (u2) |
| M18 | Reproduced | | V18 u2.out: "Tarih büyük veya eşittir 2026-11-03" → "75 satır · 8 sütun"; "03.11.2026" → "75 → 51 satır" |
| M19 | Reproduced | | V19 a2: "Tarih ≥ 03.11.2026" → "186 → 57 satır", row 1 "03.11.2026 00:02 · Gece"; "Vardiya eşittir gece" → 67 rows starting "02.11.2026 23:06" (10 + 57) |
| M20 | Reproduced | | V20 u2.out: blank start pivot Tarih×Vardiya → "189 → 183 satır", row 1 "02.11.2026 07:06 \| — \| — \| 137 \| 137", header "Tarihabc" |
| M21 | Reproduced | | V21 a2: "Bölge eşittir A Blok" → 41 = {'A Blok':38,'a blok':3} ('A Blok ' dropped); "Vardiya eşittir gece" → 67 Gece. clean_1sheet "sabah" → 27 = Sabah 25 + sabah 1 + SABAH 1. keys.xlsx pivot rows "P001 160" and "p001 10" apart, while the lookup matched p001 → "Ayşe Kaya" |
| M22 | Reproduced | | V22 a6: EN "Filter: Toplanan Adet is greater than 1,000 · 186 rows · 13 columns", no error. TR "1.000" → "186 → 0 satır" |
| M23 | Partly | Commas are rejected in EN (`ROUND(…, 1)` → "…sorun var: ', 1)'", `IF(…,"B","K")` → "…',\"B\",\"K\")'"), and ";" works. But the EN help itself says "functions separated by ;" and its example uses ";". The wording is ambiguous; the help is not contradictory | V23 a6 output "EN help", "EN round comma err" |
| M24 | Reproduced | | V24 a6: the dialog titled "Calculated column" shows "Formül anlaşılamadı, şu kısımda sorun var: ', 1)'. Sütun adlarını köşeli parantez içinde yazın…" |
| M25 | Reproduced | | V25 a2: "'Adet/Saat' adlı sütun zaten var. Başka bir ad seçin veya 'üzerine yaz'ı işaretleyin."; modal fields only f_name and f_formula (x2) |
| M26 | Reproduced | | V26 u3.out: "'Ekip' adlı sütun zaten var. Farklı bir ad verin veya 'üzerine yaz'ı seçin."; controls Arama tablosu, 2 keys, checkboxes Ad Soyad/Ekip, Bulunamazsa yazılacak |
| M27 | Reproduced | | V27 x2/u3: f_key default "Tarih", f_key2 "Personel ID" (sample flow and keys→pers2: `['pers2','Tarih','Personel ID']`) |
| M28 | Reproduced | | V28 a2 "GRUPLA multi [False, False, []]" |
| M29 | Reproduced | | V29 a6/l2: after "Yeni günün…" then "English" → URL /?lang=en, 0 datasets, #work display none, localStorage keys ['shiftflow_dil'], no dialog |
| M30 | Reproduced | | V30 l2: after adding a step, reload fired no dialog (beforeunload included) and 0 datasets with #work hidden. Hero "…bir akış olarak saklar" and "Sayfayı kapattığınızda silinir" both on the page |
| M31 | Reproduced | | V31 en.xlsx: "Toplam" row, "Genel Toplam 5247…", file names ShiftFlow_rapor.xlsx / ShiftFlow_akis.json, JSON name "Yeni iş akışı" |
| M32 | Reproduced | | V32 a1: double-click on "1.Filtre" leaves the modal hidden; .step-tools = Kapat, ↑, ↓, Sil |
| M33 | Reproduced | | V33 u2.out: "'Tarih' bir tarih sütunu; 'bugün' tarih olarak anlaşılamadı (örn. 31.12.2026)." |
| M34 | Reproduced | | V34 u4.out: wms_1254 selected, 6 clicks → "Şu an: 08.11.2026 verisi", toast "08.11.2026 günün verisi yüklendi…", wms_1254 still 30 rows from 02.11; m34.xlsx "Vardiya verisi" dated 08.11.2026 |
| M35 | Reproduced | | V35 l1.out (1366x800): #add-menu rect top −265.25, scrollY 0; clicking "Filtre" times out; l1_menu.png |
| M36 | Reproduced | | V36 a1: all `li.step` [tabIndex −1, role null] |
| M37 | Reproduced | | V37 k1: Escape from Filtre/Hesaplanan/Eşleştir → activeElement BODY. In Hesaplanan sütun, Tab 17 leaves the modal (BODY, Hakkında, English, …), and the last Tabs and Escape land on the dataset `LI` |
| M38 | Reproduced | | V38 a3: "2.(kapalı) Eşleştir… 186 satır · 8 sütun"; Personel performansı "✓ … 186 → 19 satır", row "Ayşe Kaya \| Toplama 1 \| 864"; e_toggle.xlsx has the same named rows while Vardiya verisi has no Ad Soyad/Ekip |
| M39 | Not reproduced | After blank start, clicking "Örnek akışı kur" loaded the sample flow: 4 datasets ("Vardiya verisi Kaynak · 6", …, "Personel performansı Grupla") and the toast "Örnek akış kuruldu…" | V39 a4.py "after demo click" |
| M40 | Reproduced | | V40 e1.xlsx Personel listesi row 20 `('Toplam', None, None)` |
| M41 | Reproduced | | V41 header "Bölge \| Akşam \| Gece \| Sabah \| Genel Toplam" (screen and e1.xlsx) |
| M42 | Reproduced | | V42 rows 5–6 "Yüksek Raf", "a blok" |
| M43 | Reproduced | | V43 a2 notice: "…ayrı değer sayılıyor. 7. adım bunları ayrı gruplar olarak hesaplar." on the filter step |
| M44 | Reproduced | | V44 a2 YIL([Tarih]) → '2.026'; a6 EN YEAR([Tarih]) → '2.026' |
| M45 | Reproduced | | V45 a2: "'Tarih' sütununda sayı olmayan 186 değer var; toplam hesaplanamaz. 'Adet' seçin veya önce tip dönüştürün." |
| M46 | Reproduced | | V46 u3.out: dup_lookup (P004 twice) and pers2 (P004 twice): "…birden çok kez geçiyor (örn. p004)…" |
| M47 | Reproduced | | V47 a6 EN: "7 \| Genel Toplam \| 5.247 \| 6.061 \| 4.716 \| 16.024"; Vardiya row "122,7", "7,14" |
| M48 | Reproduced | | V48 a6: "Validation: 'Hata %' 0 – 10 range: 1 rows outside (row 175)" |
| M49 | Reproduced | | V49 a6: "3.Calculate: Adet/Saat = YUVARLA(…; 1)", "5.Conditional: Durum = EĞER(Adet/Saat is greater than or equal to 90; …)" |
| M50 | Reproduced | | V50 TR help "; ile ayrılan Türkçe fonksiyonlar", hint "YUVARLA, EĞER, VE, YADA…"; EN hint "(Turkish Excel names work too)"; TR `ROUND([Toplanan Adet]/3; 1)` accepted (a2) |
| M51 | Reproduced | | V51 a4: "Şu an: 03.11.2026" → dblclick → "Şu an: 05.11.2026 verisi" |
| M52 | Reproduced | | V52 a4: #day-info '' before the click, "Şu an: 03.11.2026 verisi" after |
| M53 | Reproduced | | V53 a4: "Şu an: 03.11.2026 verisi"; new grid dates 03.11 ×130, 04.11 ×47; start data had 57 rows on 03.11 (M19) |
| M54 | Reproduced | | V54 l2: confirm "Mevcut veri ve adımlar silinir. Devam edilsin mi?" → list "Vardiya verisi Kaynak, Personel listesi Kaynak" |
| M55 | Reproduced | | V55 k1 AX tree buttons […, 'Sil', 'Sil']; outerHTML `aria-label="Sil" data-del="Bölge özeti"` |
| M56 | Reproduced | | V56 l1 (390x844): [[18,21],[18,21]] |
| M57 | Reproduced | | V57 k1: after Enter, focus = BODY; li has no role/aria-selected/aria-current, only class "active" |
| M58 | Reproduced | | V58 a1: #notice role None, aria-live None |
| M59 | Reproduced | | V59 `<span class="step-icon st-warn" aria-hidden="true">!</span>`, no text equivalent |
| M60 | Reproduced | | V60 `<th>Bölge<span class="type">abc</span></th>`, no caption, 0 th[scope] |
| M61 | Reproduced | | V61 rgb(154,98,0) on rgb(232,240,250), 12px; computed ratio 4.43:1 |
| M62 | Reproduced | | V62 a3: scrollWidth 2420 vs innerWidth 1350; a3_long.png |
| M63 | Reproduced | The table-wrap has overflow-x:auto, so it scrolls sideways, but nothing shows that it can | V63 l1: table 503 px wide, right edge 518 > wrap 360 px; "Genel Toplam" th starts at x=390 (fully off-screen) |
| M64 | Reproduced | | V64 l1: toast y 728–824 over step li 724–857, text ends "Uyarıya bakın ↑", notice at y 1023 (below); after opening Hesaplanan sütun the toast is still visible, z-index 60 > modal 50; l1_m_calc.png |
| M65 | Reproduced | | V65 a2: deleting step 2 → "…'Personel performansı' veri kümesini bozuyor: Personel performansı › başlangıç (Grupla: …): Sütun bulunamadı (Grupla: …)… Rapor biçimi değişmiş olabilir…" (step text twice), shown in #notice. Moving Adet/Saat below Koşullu (a5) and `[toplanan adet]*2` give the same "Rapor biçimi…" text |
| M66 | Reproduced | | V66 a3: sh 731, ch 640, st 0; new step top 854.5 > list bottom 853 |
| M67 | Reproduced | | V67 a3: "Bölge özeti 2 Grupla", "bölge özeti Grupla" created; no error and no new toast |
| M68 | Reproduced | | V68 #preview-title "Önizleme — başlangıç" above the pivot |
| M69 | Reproduced | | V69 "Kaynak · 6" with 6 steps (1–6) |
| M70 | Reproduced | | V70 "1 satır dışında (satır 175)"; e1.xlsx row 176 = SP-50178, P010, 23/3, 13.04 |
| M71 | Reproduced | | V71 a3: toast "Önüne 'Yazımı birleştir' adımı eklendi. Geri almak için ↶."; Bölge özeti still only the Pivot step; Vardiya "7.Yazımı birleştir (boşluk/harf): Bölge"; 1035+283=1318, 1592+194=1786, 704+160+39=903, sum 4007 ✓ |
| M72 | Reproduced | | V72 a2: Filtre modal-body has 0 buttons; f1.json filter `"conditions":[…],"mode":"and"` |
| M73 | Reproduced | | V73 u2.out TOPLA vals ['19','195','11','1.250'] |
| M74 | Reproduced | | V74 a2: "Formül anlaşılamadı, şu kısımda sorun var: '%'…" |
| M75 | Reproduced | | V75 u2.out: "'Süre (dk)' 10 – 5 aralığında: 189 satır dışında (satır 1, 2, 3, 4, 5…)" |
| M76 | Reproduced | | V76 u1.out keys.xlsx row 2 "03.11.2026" between "02.11.2026 23:00" and "03.11.2026 01:00" |
| M77 | Reproduced | | V77 own.xlsx Kg/Adet 4.752 / 0.834 with `#,##0.00` (preview "4,75"); e1.xlsx Personel performansı D3 = 120.4625 (`#,##0.00`) |
| M78 | Partly | On first open the loader ("Hesaplama motoru yükleniyor…") replaces the welcome content (#welcome height 0) and `#lazy-note` stays hidden, but here it lasted about 6 s, not ~15 s. The time depends on cache and network | V78 l1.out "loader gone after 6.2", l1_load.png |
| M79 | Reproduced | | V79 u3.out "Pivot: satır [Personel ID], sütun [], değer [Toplanan Adet (Toplam)]" |
| M80 | Reproduced | | V80 a3 "7.Hesapla: C19 = =YUVARLA([Toplanan Adet];0)" |

## Seen while verifying (not counted)
- Multi-sheet xlsx: only the first sheet is loaded, with no sheet choice and no mention that other sheets exist (c_twosheets → sheet "Rapor", the "Ikinci" sheet is ignored). Seen from fresh starts in u1/u2, but this is a different claim from M2.
- The "Örnek akış kuruldu…" toast still showed the old text after later actions (Grupla creation, a3), so a new action can look as if it got that message.

80 candidates · 74 reproduced · 4 partly · 2 not reproduced · 0 not testable
