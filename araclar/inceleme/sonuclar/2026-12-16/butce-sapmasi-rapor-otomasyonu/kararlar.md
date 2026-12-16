| ID | Verdict | Severity | Corrected claim (if Partly) / what you saw | Evidence |
|---|---|---|---|---|
| M1 | Reproduced | 3 | All three cases | V1: blank/S2/Nov: sentence "Seçili dönemde bütçeyi aşan bölüm–gider kaydı yok."; 0 kayıt beside 8 bölüm (Nov: 0). A separate banner does say "toplam boş bırakıldı". txt/s_blank.txt, txt/s_S2.txt |
| M2 | Reproduced | 3 |  | V2: missing: 14,46 / 12,44 / -16,30; blank and S2: 17,74%; base 19,36 / 18,24 / -6,14. txt/s_missing.txt |
| M3 | Reproduced | 3 | Pano A2 has a generic line on every report ("Eksik aylık tutarlar 0 sayılır"), but names no department | V3: LibreOffice recalc: E4=2.576.611.600,75, E5=2.345.792.317,24, E7=9,84%, Aleyhte; Gider Seçim Toplam 2.576.611.600,75; Yönetici Özeti B5:B9 empty; 9 rows |
| M4 | Reproduced | 3 |  | V4: Dialog only "6 bölüm–gider açıklaması yüklendi."; "BENIM YORUMUM" gone from item 1 |
| M5 | Reproduced | 3 |  | V5: After reload and after English: note, months and saved view gone, cost folder back to /app/ornek/maliyet; no dialog event (listener attached) |
| M6 | Reproduced | 3 |  | V6: EZ62/EZ63 empty in all 12 sheets; sum EZ60=1116; all four charts draw 1.116, 1.112, …; no note in page text |
| M7 | Reproduced | 2 |  | V7: S2: Genel and Detay totals "—", ranking empty; Bölüm analizi still shows budget 3.440,94 |
| M8 | Reproduced | 2 |  | V8: Dialog: "Kaynak yolları … kaydedildi …" only; then 12/12 bölüm, 4,28%, Beklenen 12 / Okunan 3 / 99 |
| M9 | Reproduced | 3 |  | V9: Mudurluk_03: B5:B12 empty, B13 "0 / 30", B15 "0 kalem (0 aleyhte)", B18 "0 kalem" |
| M10 | Reproduced | 2 |  | V10: 33 İncelenecek konu; report window text before/after has no mention. txt/s_missing.txt |
| M11 | Reproduced | 2 | Only trace: the revision count goes 26 to 27 | V11: Card 40,54 "güncel bütçenin altında"; İncelenecek 0; in the file FI65:FI91 sums to 81.638.365,94 but FI92=32.655.346,37 |
| M12 | Reproduced | 2 |  | V12: Row -2,07 / -0,25% vs window 2.069.708 / 0,25%; Yönetici Özeti B7 8.444.410,18 vs Genel Özet F18 -8.444.410,18; the other sheets split as claimed |
| M13 | Reproduced | 2 | The percent column carries a different label ("aşım oranı"), so it is inconsistent rather than miscalculated | V13: F18 -8.444.410,18 / G18 +0,25%; F6 -71.842.533,64 / G6 +20,54%; app -20,54% |
| M14 | Reproduced | 2 |  | V14: K formula =IF(LEN(TRIM(Giderler!M9))>0,"Açıklandı",…), M9 starts "[Kontrol bekliyor — önceki dönemden]"; Açıklama Durumu D4 "Kontrol bekliyor" |
| M15 | Reproduced | 3 |  | V15: Dialog "korunuyor / Tutarlar aynı / Bütçe: 72,48 M TL"; Giderler!H7 empty; no Giriş-Ücret row in Açıklama Durumu; counter 6 to 5 |
| M16 | Reproduced | 3 |  | V16: Merged file contains only the H7 text (Alt Gider Açıklamaları!D2); dialog "İşlem tamamlandı." |
| M17 | Reproduced | 2 |  | V17: "Müdürlük dosyası eksik. Kapsanmayan bölümler: Giriş, Paketleme, Tartım, Toplama, Yükleme, İade Kabul"; no file |
| M18 | Reproduced | 2 |  | V18: 150 of 150 rows in general and merged file; Alt Gider Açıklamaları!D2 holds the Yerleştirme comment |
| M19 | Reproduced | 2 |  | V19: P4/Q4 "Önceki yıl bütçesi" / "Güncel yıl bütçesi"; P5 341.742.131,48 = Yıl Sonu Tahmini F2 (2026) of the sample report; Q5 338.041.305,37; EN: "Previous year budget" / "Current year budget" |
| M20 | Reproduced | 2 |  | V20: budget: Y5=3 (changes in Eki, Kas, Ara); zerobud: 12 |
| M21 | Reproduced | 3 |  | V21: 11.028 / 12.111 / 13.197 / 14.285, "Birim: adet"; months 1.099–1.109 |
| M22 | Reproduced | 2 |  | V22: Kira: hacim 2.729.746, birim maliyet -2.315.804, sapma 413.942 |
| M23 | Reproduced | 2 |  | V23: B7 35.396.274,86, B8 5,30%, B15 "0 kalem (0 aleyhte)", tables "Yok"; Teknik Hizmetler Ücret -3.241.865 |
| M24 | Reproduced | 2 |  | V24: Screen (78); B15 "3 kalem (0 aleyhte)"; B16 1.000.000; Trend C3 83.333,33; largest 0,84 (11,41%) |
| M25 | Reproduced | 2 |  | V25: Screen 0 and "0 kaynak uyarısı"; B14=96, rows 146–241 identical text |
| M26 | Reproduced | 2 |  | V26: 96 then 75; Mudurluk_03 B14=3 |
| M27 | Reproduced | 2 | Excel itself recalculates on opening (fullCalcOnLoad); affects previewers, Protected View and scripts | V27: data_only: Pano E4:E6, B12, B24, C32, F43 and panel cells = None; Önemli Sapmalar K4 None |
| M28 | Reproduced | 2 |  | V28: Recalculated: both cases E4=0, E5=0, E8 "Bütçede"; Pano B4:B6 showErrorMessage=False, panel =True |
| M29 | Reproduced | 2 | Checked in LibreOffice | V29: "###" in PDF pages of Bütçe - Bölüm/Müdürlük/Direktörlük and Trend; <cols> only 1–2 (sheet14) and no 3–14 in Trend |
| M30 | Reproduced | 2 |  | V30: Genel Özet C:H = 62, Giderler 48 columns of 62, Birim Maliyet the same; full month list in headers |
| M31 | Reproduced | 1 |  | V31: 143 and 88 pages (Letter); only Yönetici Özeti landscape + fit; Genel Özet pages 5–11 |
| M32 | Reproduced | 2 |  | V32: Toast "Kaynak dosyaları değişmiş; …"; opens after "Yalnız kaynakları yenile"; same with another folder |
| M33 | Reproduced | 2 |  | V33: 14 samples over about 14 s: form unchanged, button disabled=false; same in merge. shots/M33_5.png |
| M34 | Reproduced | 2 |  | V34: Both cases "File is not a zip file" + generic retry line; old figures, "Güncel" |
| M35 | Reproduced | 2 |  | V35: openpyxl text shown; inputs 2 to 0. shots/M35.png |
| M36 | Reproduced | 2 |  | V36: A: D18 only, "0 kaynak uyarısı". B: EI86, EI80 and total row, no EI88 |
| M37 | Reproduced | 2 |  | V37: Konum D18 for Ürün Kabul and Sayım; D18 = 2020-01-01 header; values in CG25 / CG29 |
| M38 | Reproduced | 1 |  | V38: "Fark TL: None"; "Fark TL: -827688.85" |
| M39 | Reproduced | 2 | The page also says "Endeks eşleşmeli 11 bölüm" | V39: İncelenecek 0; no Giriş row; 44,95 vs 48,90 |
| M40 | Reproduced | 2 |  | V40: 950 vs 1.099; no finding |
| M41 | Reproduced | 2 |  | V41: 21,89% / -20,19%; İncelenecek 0 |
| M42 | Reproduced | 2 | The collapsed "Hesaba alınmayan bölümler" list does mention missing revenue, without the cell | V42: Text as quoted for empty CG19 and for 2020 (Kontrol!D19 filled) |
| M43 | Reproduced | 2 |  | V43: "12/12 bölüm … Müdürlük: 1/4" above "3 bölüm"; with none ticked "0 bölüm" |
| M44 | Reproduced | 1 |  | V44: All 12 departments, 6 sub-divisions, 4 sites stay ticked and enabled; then "Seçime uygun bölüm ve dönem yok." |
| M45 | Reproduced | 2 | A notice above says cards only add actuals when several years are chosen | V45: 666,61 = 308,54 + 358,07; Personel 300,63, budget "—" |
| M46 | Reproduced | 2 | İşlem adedi has a year-on-year row, but for counts | V46: Headers as quoted; Yönetici Özeti rows 5–18 without prior year |
| M47 | Reproduced | 2 |  | V47: yerlestirme, zzz: "Seçimde bütçe aşımı yok."; yerleştirme 26 rows; 234 without search |
| M48 | Reproduced | 2 |  | V48: Escape and ×: closed, no confirm, value empty on reopening |
| M49 | Reproduced | 2 |  | V49: No such menu; Rapor rows are the four named, in Tablo düzeni and Ayarlar.xlsx |
| M50 | Reproduced | 2 | The report window does say names from source files stay as they are; the screen translates them | V50: Exec. Summary row 22 "Depolama / Yerleştirme / Ücret giderleri" vs "Storage / Put-away / Wages" |
| M51 | Reproduced | 1 |  | V51: chart1–3.xml hold the three Turkish titles |
| M52 | Reproduced | 2 |  | V52: All five steps show the quoted Turkish texts |
| M53 | Reproduced | 2 |  | V53: 1440: last full label Eyl, 640 vs 590; 1280: Ağu, 640 vs 501; Personel stops at Haz (1440) / May (1280). shots/M82.png |
| M54 | Reproduced | 2 |  | V54: Both 0×0; no entry among visible buttons; banner is plain text |
| M55 | Reproduced | 2 |  | V55: scrollWidth 461, clientWidth 390; ↓ 374–402, Sıfırla 409–461 |
| M56 | Reproduced | 2 |  | V56: Button left 2,9 px, dialog left 17 px; scrollLeft stays 0. shots/M56.png |
| M57 | Reproduced | 2 |  | V57: Text box height 5 px. shots/M57.png |
| M58 | Reproduced | 2 |  | V58: Wrapper 324 px wide; Bütçe starts at 388 px. shots/M58d.png, M58p.png |
| M59 | Reproduced | 2 |  | V59: BODY in all three cases |
| M60 | Reproduced | 1 |  | V60: Toast, 0 kayıtlı, button unchanged |
| M61 | Reproduced | 2 |  | V61: Default "kayıt yok", "2 mevcut açıklama"; under Tümü inputs disabled |
| M62 | Reproduced | 2 |  | V62: 6 to 0 to 6; only "＋ Açıklama ekle" |
| M63 | Reproduced | 1 |  | V63: Banner Ocak–Aralık, card Ocak–Ekim |
| M64 | Reproduced | 1 |  | V64: 2024 and 2025+2026: banner as quoted |
| M65 | Partly | 2 | On Genel durum and Birim maliyet the prior-year comparison is missing for years other than 2026; İşlem adedi does show it (2024: +3,50%) | V65: Genel "—", one BM column; tr65 output; 2025 report C18 = 2.731.027.959,03 |
| M66 | Reproduced | 1 |  | V66: Card "—"; row 7.584.000 and 75.504.000 |
| M67 | Reproduced | 2 |  | V67: No warning in window; blank cells and "Bütçe yılı dışında" as listed; Genel Özet C18 filled |
| M68 | Reproduced | 1 |  | V68: Screen 44,57 and 50,66; N5, N9, N13, N17, N18 and Hacim F5:I5 empty |
| M69 | Reproduced | 1 |  | V69: 25 vs 24 sheets, difference: Açıklama Durumu |
| M70 | Reproduced | 1 |  | V70: B6 control.xlsx, B7 index.xlsx |
| M71 | Reproduced | 1 |  | V71: M9, G2 "/yuklenen/…", J "web_user", K "2026-12-15T23:56:39" |
| M72 | Reproduced | 1 |  | V72: "done", "Dashboard kapsamı" |
| M73 | Reproduced | 1 |  | V73: 13 files in the first run; second run none |
| M74 | Reproduced | 1 |  | V74: 12 rows "Eklendi"; İncelenecek konu 0 |
| M75 | Reproduced | 1 |  | V75: "≥ TL 1.000.000", "≥ TL 83.333 per month" beside 85,744,364; Turkish file names |
| M76 | Reproduced | 1 |  | V76: "(kapanış 2026-10)", "1 departments × 1 years" |
| M77 | Reproduced | 1 |  | V77: 30 coded labels, empty values, "BF59: 2020-01-01 00:00:00", "BF65: 1873591.19" |
| M78 | Reproduced | 1 |  | V78: All three texts seen |
| M79 | Reproduced | 1 |  | V79: Five links, no bundle |
| M80 | Reproduced | 1 |  | V80: Names as quoted; Direktorluk_Aciklamali_20261215_235943_175000.xlsx |
| M81 | Reproduced | 1 |  | V81: With S2 even Sayfa, Konum, Sorun fall outside: dialog right edge 1220, "Yapılacak işlem" 1955–2420 (scrolls sideways) |
| M82 | Reproduced | 1 |  | V82: shots/M82.png |
| M83 | Reproduced | 2 |  | V83: rgb(52,81,98) on rgb(75,125,175) = 1,94:1 |
| M84 | Reproduced | 2 | Points carry value tooltips, but the chart name is generic | V84: AX tree: 4 identical on Personel; Genel 2 + 1 |
| M85 | Reproduced | 2 |  | V85: AX tree: six buttons named "＋"; aria-expanded present |
| M86 | Reproduced | 2 |  | V86: AX tree: dialog name empty |
| M87 | Partly | 1 | The banner covers the lower third of "English" at 1440×900 (853–872 px, banner from 866) and the lower half at 1024×768 (726–745, banner from 734); the link is cut, not hidden | V87: shots/M87_1440.png, M87_1024.png |
| M88 | Reproduced | 1 |  | V88: shots/M88.png |
| M89 | Reproduced | 1 |  | V89: Computed text-align right in all three tables |
| M90 | Reproduced | 1 |  | V90: "(%20,54)" and "-0,25%", "19,36%" |
| M91 | Reproduced | 1 |  | V91: One URL and title over 7 pages; Back leaves the app (about:blank) |
| M92 | Reproduced | 1 | 3 pages on A4 here, not 4; monthly chart also breaks across pages | V92: No @media print rule; shots/M92-1..3.png |

Severity: 3 = wrong or lost data, wrong number, broken file, main task blocked; 2 = misleading or blocking flow, serious accessibility barrier; 1 = appearance and wording.
Evidence paths are relative to this folder. Excel recalculation was done in LibreOffice; desktop Excel was not available.

92 candidates · 90 reproduced · 2 partly · 0 not reproduced · 0 not testable
