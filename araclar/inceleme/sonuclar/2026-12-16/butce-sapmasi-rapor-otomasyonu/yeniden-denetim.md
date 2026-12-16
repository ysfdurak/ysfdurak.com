# Re-check: Bütçe Sapması demo (fixed build, http://localhost:8101/demo/)
Scripts *.py, screen text txt/, reports dl/, pictures shots/. Excel recalculation done in LibreOffice.

## Severity 3 (all 10 rerun)
| ID | Result | Seen |
|---|---|---|
| M1 | gone | blank/S2: complete departments are ranked, "Eksik veri nedeniyle sıralanamayan 1 (S2: 2) bölüm–gider kaydı: Giriş"; 233 records; 8 departments "Eksik verisi olan hariç: Giriş". November: "Eksik veri nedeniyle sıralanamadı", "—". |
| M2 | gone | "Oran hesaplanamadı. Gerçekleşen gideri eksik bölüm: …"; directorate total "—". |
| M3 | gone | Pano, Gider Seçim Paneli and Yönetici Özeti: banner "Kapanış kaynağı eksik · Toplama, Paketleme, Yükleme", totals blank. |
| M4 | gone | Typed comment kept, "1 mevcut açıklama korundu: …", replacing is a separate button and is reported. |
| M5 | gone | Comment, months, saved view and uploaded folder survive reload and TR/EN switch; toast says they are kept only in this tab. |
| M6 | gone | Personel 3 and 4: "Kaynakta bütçesi boş bölüm: 12 · Çizgide kullanılan gösterge bütçesi: Personel 2", legend "kaynakta yok". |
| M9 | gone | Mudurluk_03: B15, B17, B18 "Veri yok", banner on top. |
| M15 | gone | "1 açıklamanın tutarı değişti; yeniden doğrulayın"; comment stays in Giderler!H7 with a tag and in Açıklama Durumu. |
| M16 | gone | Group and TOPLAM texts are in Alt Gider Açıklamaları D3/D4; dialog: "2 grup/toplam satırı açıklaması da eklendi". |
| M21 | gone | Button and unit say "adam-ay". |

## Severity 2 sample (41 rerun, owner decisions left out)
| ID | Result | Seen |
|---|---|---|
| M7 | gone | Budget 3.440,94 shown; "11/12 bölümün toplamı 3.159,81 · Eksik: Giriş". |
| M8 | gone | "3/12 bölüm okundu" + names + "99 açık konu var". The header still starts with "12/12 bölüm" but is followed by the missing names. |
| M10 | gone | Open-issue count before and after creating the report. |
| M14 | gone | "Kontrol bekliyor" (5), the rest "Açıklama gerekli". |
| M17 | gone | Names the division files that were not chosen. |
| M18 | gone | 6 "Açıklandı"; others "Müdürlük dosyalarında açıklanır", after merging "Açıklama yok". |
| M19, M20 | gone | "Önceki ay / Kapanış dosyasındaki yıllık bütçe"; "Değişen ay sayısı". |
| M25, M26 | gone | Warning count 0 with complete data, 3 with the missing file. |
| M27 | gone | All formula cells have stored values. |
| M28 | gone | Typo or mismatching filters: "Filtre seçimleri eşleşmiyor…", blank totals; validation on. |
| M29, M30 | gone | No "###" in the 47-page PDF; widths 14–33. |
| M32 | gone | "Hesap nasıl oluştu?" opens after both refreshes. |
| M33 | gone | Form replaced by live progress text. |
| M34 | gone | File named in plain Turkish; other files are read. |
| M35 | gone | "Genel raporu seçin.", both inputs stay. |
| M36, M37 | gone | Sheet and cell given (Giriş EI67 / EI88; control total CG25). |
| M39, M40 | gone | Findings for EI64 (0 transactions) and EI60 (negative); "11/12 bölüm kıyasta". The negative still enters the total, and the app says so. |
| M41, M42 | gone | "Şirket cirosu diğer aylardan 10 kattan fazla farklı" (CG19; only in Kontrol merkezi, the 21,89% card itself has no note); "Şirket cirosu eksik · 2026-10 (Kontrol!CG19)". |
| M43 | gone | "3/12 bölüm … Daraltılan: Müdürlük: 1/4". |
| M47 | gone | yerlestirme finds 26 rows; zzz: "Aramaya uyan kayıt yok". |
| M48 | gone | Confirm before closing with unsaved text. |
| M52 | gone | Report result, wrong close, import error, carry-over and banner are English. |
| M53 | gone | All ten months visible at 1440 and 1280 px. |
| M54–M58 | gone | Audit and language buttons on the phone; no sideways scroll; labels 15 px; variance column visible. |
| M59 | gone | Focus stays or goes to the page title. |
| M61, M62 | gone | Comments editable; "6 açıklama başka ay seçiminde kayıtlı: Ocak–Ekim". |
| M67 | gone | 2025 report: prior-year rows and "Bütçe yılı dışında". |
| M84–M86 | gone | Distinct chart, button and dialog names. |

## Totals against the raw workbooks (openpyxl recomputation)
- Jan–Oct 2026: actual 3.449.383.390,31, budget 3.440.938.980,13, prior year 3.004.130.754,88; screen, Yönetici Özeti, Genel Özet (12 departments and total), Pano and Gider Seçim Paneli agree to the kuruş. Forecast 4.117.030.835,77, annual budget, OPEX 19,36%, transactions 69.216.031 and gross overrun 230,82 M also match.
- Subsets match: Ocak+Eylül, Depolama, 2023, close 2026-09 with the September files, panel for 2025, Sayım/Ocak, Pano filters.
- LibreOffice recalculation = stored values, 0 differences: all 5 sample files, plus missing, S1, October only, 2025, English, carried-over comments and merged file (about 103.000 formulas in each general file).

## New problems
No new severity 3 or 2 problem.
- N1 · severity 1: English report, Executive Summary A2 "January–October 2026 · Kaynak kapanış 2026-10": half Turkish. Repro: &lang=en, Create report, open Direktorluk_Genel.
- N2 · severity 1: with no department selected (Müdürlük: none, or Depolama + Kuzey Kampüs) Genel durum says "Seçili dönemde bütçeyi aşan bölüm–gider kaydı yok." under "0 bölüm"; the notice "Seçime uygun bölüm ve dönem yok." is shown above it.
