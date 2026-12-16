# Verdicts · site

| ID | Verdict | Severity | Corrected claim (if Partly) / what you saw | Evidence |
|---|---|---|---|---|
| M1 | Reproduced | 3 |  | V1: calc.py: 1.800 -> "Takt = 14.000 sn / adet", "Saatte 0", "0,0 → 1"; 1800 -> 14,0 / 257 / 3,6 → 4; "1.200 1.350" -> Darboğaz 1,4 sn, 2.667; "1.250 1.300 1.275" -> Ortalama 1,28 sn. No warning text |
| M2 | Reproduced | 3 |  | V2: ws.py, undo.py: own text/row gone in all 4 tools, dialog log empty, no "Geri al" control, Ctrl+Z does not restore (tried on 8D); all four clear buttons do ask |
| M3 | Reproduced | 3 |  | V3: commas: 68%, station 5, minimum 5; dots: 86%, station 3, minimum 4 |
| M4 | Reproduced | 2 |  | V4: EN and TR: only the range message is shown; WBGT result gone; field hint "Only used in direct sun" |
| M5 | Reproduced | 2 |  | V5: xl.py + LibreOffice recalculation: REBA TR/EN with the zeros empty, or 1 cell empty -> C25:C31 empty; NIOSH TR/EN with 1 empty -> C14:C22 empty; no input prompts or comments. Full input gives REBA 10, LI 1.84 |
| M6 | Reproduced | 2 |  | V6: openpyxl data_only: every formula cell None in all 5 files (28, 28, 36, 36, 126 formulas). Files are flagged to recalculate on load, so Excel itself will fill them |
| M7 | Reproduced | 2 |  | V7: niosh 0 / NIOSH 1 / nıosh 1; ishikawa 0/1; FINE 0; PIVOT 0; gurultu 0. Rota: power bi, nabiz, sirdas, kiyas, VIDEO 0; Power BI 3, nabız 1, Kıyas 1. Header search finds NIOSH for niosh |
| M8 | Reproduced | 2 |  | V8: Streç sarma 15–60, Etiket yazdırma ve yapıştırma 15–35; no removal step in either table; safety sentence present |
| M9 | Reproduced | 3 |  | V9: caption "normal × (1 + tolerans)"; image 5,867 -> 6,902 (= ÷0,85); guide and method page ÷(1 − tolerans). img/zaman-et_1.png |
| M10 | Reproduced | 2 |  | V10: img/reba-nas_1.png (gövde 4, boyun 1, kavrama 0, aktivite 0 = 8), reba-nas_3.png (8 -> 4); table 10 -> 5; egitmenler "REBA 10, senaryoda 6"; EN caption 10 |
| M11 | Reproduced | 2 |  | V11: both languages; bullets VM, HM, DM, AM; FM stays 0.72 in the recalculated After column |
| M12 | Reproduced | 2 |  | V12: no recover/toparlanma/dinlenme text on either page; FM at 4/min 0.84 vs 0.45 |
| M13 | Reproduced | 2 |  | V13: table and tool sample: same control 6 and 4; weighing 3 vs scale 4; mandatory barcode 2 vs scale 1; "tartım yok" 7 |
| M14 | Reproduced | 2 |  | V14: 80 Düşük, 100 Orta, 200 Yüksek; limits not on the page; FAQ "Evrensel bir eşik yoktur" |
| M15 | Reproduced | 2 |  | V15: dl/fmea.csv header and dl/print_fmea.pdf: no action, owner, date or new score columns |
| M16 | Reproduced | 2 |  | V16: img/makine-d_2.png: RT-HID 13,2 sa %42, SR-TRY, FL-HID, KV-BNT; text ranks Akü / şarj 310 dk first |
| M17 | Reproduced | 2 |  | V17: table "Küçük duruşlar … Performans"; example subtracts "kayıtlı küçük duruş 10" -> 380 ÷ 450 |
| M18 | Reproduced | 2 |  | V18: "Şelale…" paragraph follows nabiz-oee image (77,7 / 99,7); none of the images is a waterfall |
| M19 | Reproduced | 2 |  | V19: img/mtbf-mtt_0.png: 1 failure 714–717 sa, 2 failures 355 sa in 30 days = 720 h base; text "Kullanılmamalı" |
| M20 | Reproduced | 2 |  | V20: the sentence is followed directly by "Her parça farklı…"; table has no minutes |
| M21 | Reproduced | 2 |  | V21: table, and calculator REBA 4 and 6 "investigate, change soon" vs 8–10 "investigate and change soon" |
| M22 | Reproduced | 2 |  | V22: method page "blocks every connection except to the app's own address"; privacy §3 lists Video Work Study (browser) as measured; TR same |
| M23 | Reproduced | 2 |  | V23: summary and project header 7 days; §4 and demo steps 24 hours; TR same |
| M24 | Reproduced | 2 |  | V24: TR and EN: the five names are in neither list of §3, only in the top table (Kesit also as a footer link) |
| M25 | Reproduced | 2 |  | V25: "Zimmet, Kalkan, Nabız and Emanet above are in pilot"; Emanet is in Live on the roadmap and has a project page |
| M26 | Reproduced | 2 |  | V26: both sentences on the page; "load test: not done yet" on all six named project pages |
| M27 | Reproduced | 2 |  | V27: card "0.05 s, no errors"; Emanet page "load test: not done yet" and "Not yet measured with 1,000 concurrent users" |
| M28 | Reproduced | 2 |  | V28: home 22, project page 43, both languages |
| M29 | Reproduced | 2 |  | V29: 89 in the "How it was verified" line, 90 under Results on the same page (TR and EN); method page "90 automated tests" |
| M30 | Not reproduced |  | All 20 project pages (TR and EN) have "Known limit / Bilinen sınır" inside the collapsed "How it was verified" panel; Duruş, Video Work Study, Diyalog and İngilizce Atölyesi name a missing expert or teacher review there | V30: kl2.py, opened the panel on each page |
| M31 | Reproduced | 2 |  | V31: projects and home 5 + 5; roadmap live: Operations 4, Work and Teams 6 including Emanet |
| M32 | Reproduced | 2 |  | V32: 13 in the text; browser filter 14 projects, server 6 |
| M33 | Reproduced | 2 |  | V33: #0d9488 on white 3.74 (kicker 12.16 px, body links), on #f5f7fb 3.49, on #e7f4f3 3.33; #d97706 on white 3.19, on its own tint about 2.7 |
| M34 | Reproduced | 2 |  | V34: EN contact 380 at 360 px and page scrolls; at 320 px: 380 contact, 355 /tr/, 362 NIOSH |
| M35 | Reproduced | 1 |  | V35: h2 left = 0 for the three headings, h1 at 20. shots/m35.png |
| M36 | Reproduced | 2 |  | V36: menu scrolls sideways (visible to about x = 368); Contact 360–445, İletişim 347–423, faded fragment only. shots/m36tr.png |
| M37 | Reproduced | 2 |  | V37: shots/print_tblank-1.png: label column 437 of 497 px (88%); filled version is the other way round |
| M38 | Reproduced | 1 |  | V38: EN home: only the header menu links to /en/guides/; nothing in body or footer |
| M39 | Reproduced | 1 |  | V39: hrefs as claimed for Budget, Measure Sieve and Pusula |
| M40 | Reproduced | 2 |  | V40: click on EN lands on /en/; 23 pages (22 guides + Eğitmenler) have href /en/; the index and 4 guides point to their English pages |
| M41 | Reproduced | 2 |  | V41: "dört konu kümesinde" followed by 01–08; /tr/rehber/ says 8 |
| M42 | Reproduced | 2 |  | V42: on 15.12.2026: decision "cuma kapanıştan önce", action row 19.12.2026 (Saturday) |
| M43 | Reproduced | 1 |  | V43: "Can Öz · 12 Aralık" vs "Can Öz · Cuma"; 8, 9, 10 Aralık match Salı, Çarşamba, Perşembe |
| M44 | Reproduced | 3 |  | V44: TR calculator, table and Excel form all "20°+ öne ya da arkaya"; EN "or any extension" |
| M45 | Reproduced | 2 |  | V45: 6,54 -> LI 1,00 Risk artmış; 13,06 -> LI 2,00 iyileştirme gerekli; EN 21.7 -> RWL 21.6, LI 1.00, Increased risk |
| M46 | Reproduced | 2 |  | V46: TR text 70 cm, 12,9, 0,93; caption 0,92; Excel V 72, RWL 12.99, LI 0.9236; EN 72 cm, 0.92; Fine-Kinney 0,93 |
| M47 | Reproduced | 1 |  | V47: page 0.89; Excel value 0.895 in format 0.00 shows 0.90 |
| M48 | Reproduced | 2 |  | V48: D 176 / 180 -> RWL 0, LI ∞, DM 0; "Limits" / "Sınırlar" list H, V, A only; PDFs state 175 |
| M49 | Reproduced | 1 |  | V49: PDF TR/EN "1–3"; page, calculator and Excel split at 2 |
| M50 | Reproduced | 1 |  | V50: note only on the EN page |
| M51 | Reproduced | 1 |  | V51: header "Bölge" in both TR tables; EN "Item" |
| M52 | Reproduced | 1 |  | V52: tabs: NIOSH formu, Örnek, Siklik |
| M53 | Reproduced | 1 |  | V53: no Kaynaklar heading on the five; TR WBGT names ISO 7243 only for the method, not for the table values; EN has the note and References |
| M54 | Reproduced | 2 |  | V54: table steps 3.1 and 2.7 (not acclimatised), max 2.6 acclimatised; text "1 to 2.5" |
| M55 | Reproduced | 2 |  | V55: glob 32,7 -> 26,6, aşıldı, +0,0; 32,6 -> 26,6, yakın, -0,0 |
| M56 | Reproduced | 2 |  | V56: 34,0 °C, "Referans belirgin aşıldı", no warning |
| M57 | Reproduced | 2 |  | V57: TR and EN; "Bütün istasyonlar takta yetişiyor" with "Darboğaz istasyon 3, 14,0 sn" |
| M58 | Reproduced | 1 |  | V58: %100, 1 istasyon taktın üstünde, Darboğaz 14,0 sn |
| M59 | Reproduced | 1 |  | V59: 3,0 → 4; 3,0 → 3; 1,0 → 2; 1.500,0 → 1500; takt 0,0 sn |
| M60 | Reproduced | 2 |  | V60: 50 s of work against 3 × 14 = 42 s; text suggests three people by redistribution only |
| M61 | Reproduced | 1 |  | V61: "enter a number between 0.1 and 200" |
| M62 | Reproduced | 2 |  | V62: both messages as claimed; the field hint does say space, semicolon or line |
| M63 | Reproduced | 2 |  | V63: 0,3 and 0,8 shown; exact 0,25 and 0,75; class not affected |
| M64 | Reproduced | 2 |  | V64: 70 -> Önemli, 200 -> Yüksek; table and PDF "20 – 70", "70 – 200", "200 – 400" |
| M65 | Reproduced | 1 |  | V65: img/fine-kin_1.png: 270 and 240 · Esaslı; caption "200–400 yüksek"; same file on the FMEA page |
| M66 | Reproduced | 1 |  | V66: columns H Risk, I Sınıf, P Kalan risk; nothing after P |
| M67 | Reproduced | 1 |  | V67: PDFs have the fields; Fine-Kinney xlsx rows 1–4 none, NIOSH xlsx only Job / station |
| M68 | Reproduced | 1 |  | V68: print snapshots (dl/print_*.pdf): no date, job or assessor for NIOSH, REBA, takt, 8D, FMEA |
| M69 | Reproduced | 1 |  | V69: img/standart_1.png: five equal green bars, 16,824 = 16,824 |
| M70 | Reproduced | 2 |  | V70: 43 / 27 / 19 / 11; text "%46" |
| M71 | Reproduced | 2 |  | V71: row survives reload; keys ka-rpn-v1, ka-8d-v1, ka-5neden-v1, ka-tutanak-v1; policy names none of them |
| M72 | Reproduced | 2 |  | V72: 5 + 7 + 5 + 2 = 19 vs 20 |
| M73 | Reproduced | 2 |  | V73: 11 + 9 + 10 + 6 = 36 vs 37; no area button shows Kıvılcım |
| M74 | Reproduced | 2 |  | V74: Dene only on Kalkan and Zimmet |
| M75 | Reproduced | 1 |  | V75: both pages |
| M76 | Reproduced | 1 |  | V76: three names in each language |
| M77 | Reproduced | 1 |  | V77: "Dört aracı aynı iş senaryosu…"; title lists five |
| M78 | Reproduced | 1 |  | V78: "SQL (6 diyalekt)" |
| M79 | Reproduced | 1 |  | V79: 07.12.2026; only such date on the EN site |
| M80 | Reproduced | 1 |  | V80: no guide entry on EN Updates; TR lists guides |
| M81 | Reproduced | 1 |  | V81: no /tr/ link in main; "No results. Try a different word." for noise, OEE, FMEA, 5S |
| M82 | Reproduced | 1 |  | V82: navigation to mailto:…&body= with an empty form, no message |
| M83 | Reproduced | 1 |  | V83: "0 proje gösteriliyor" and nothing else. shots/m83.png |
| M84 | Partly | 1 | At 390 px the Score column is off-screen (x = 507, 465, 505; wrapper ends at 370). There is no shadow or visible scrollbar, but cell text cut mid-word does hint that the table continues | V84: shots/m84.png |
| M85 | Reproduced | 1 |  | V85: 1319 px; result box position static |
| M86 | Reproduced | 1 |  | V86: sticky header 119 px, covers the field label under it. shots/m86.png |
| M87 | Reproduced | 1 |  | V87: button.btn Arial; a.btn and body Plus Jakarta Sans Variable |

Severity: 3 = 5; 2 = 50; 1 = 31

## Seen while verifying (not counted)
- Turkish contact page also scrolls sideways at 360 px (scrollWidth 372).
- Known limits are hidden in a collapsed panel, so a reader following "How I work" may miss them (why M30 was raised).

87 candidates · 85 reproduced · 1 partly · 1 not reproduced · 0 not testable
