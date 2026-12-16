# Candidates · Bütçe Sapması (merged)

First load takes 10–40 s. 'Sample data' is what a fresh page loads. Start every candidate from a fresh page. Each 'fresh page' case is independent.

### M1 · Blocker · Daily user / decision-maker
Claim: When the selection contains incomplete data (a blank or text cost cell, or a month after the close), the app states there are no budget overruns ('Seçili dönemde bütçeyi aşan bölüm–gider kaydı yok.') and shows 0 overrun records, although sections are over budget.
Repro: http://localhost:8101/demo/?pyodide=http%3A%2F%2Flocalhost%3A8101%2Fpyodide%2F (TR) · 1280×900 · fresh page, wait for data · Case A: Kaynaklar > second 'Gözat' (Maliyet dosyaları klasörü) > choose folder <calisma>/butce/P/in/blank > 'Konumları kaydet ve yenile' > wait, close the window (Giriş!EI67 emptied in 'Ekim 2026 - Dosya 1.xlsx'); open Genel durum, then Sapma öncelikleri and Bölüm analizi. Case B (fresh page): same with folder <calisma>/butce/F/S2/maliyet (same workbook, sheet Giriş: EI88 blank, EI80='yok', EI86 text). Case C (fresh page, sample data): Filtreleri aç, also tick '11 Kasım'; read the same pages.
Look for: Under 'En büyük 3 bütçe aşımı' that sentence, with '—' in the KPI cards. Sapma öncelikleri: 'Bölüm–gider aşım kaydı 0' / '0 kayıt' beside 'Net bütçeyi aşan bölüm 8' (cases A, B), while the table says 'Eksik gider/bütçe verisi nedeniyle sıralama oluşturulmadı.' Bölüm analizi in case B still shows Depolama -189,66 and Operasyon Destek -35,40 million TL. Case C: 'Net bütçeyi aşan bölüm 0', 'Bölüm–gider aşım kaydı 0' while money cards are '—'. Clean sample data: 234 overrun records.
Fix: Never say 'no overruns' on incomplete data: show 'Eksik veri nedeniyle sıralanamadı' and '—' instead of 0; rank the complete section–lines and name the excluded ones; disable or mark months after the close in the filter.
Source: P C7, P C8, F C1

### M2 · Blocker · Decision-maker / daily user
Claim: With a missing cost file or blank cost cells, the OPEX / ciro cards still show a ratio, computed without the incomplete departments, and the cards do not say that departments are left out.
Repro: http://localhost:8101/demo/?pyodide=http%3A%2F%2Flocalhost%3A8101%2Fpyodide%2F (TR) · 1280×900 · fresh page, wait for data · Case A: Kaynaklar > second 'Gözat' (Maliyet dosyaları klasörü) > choose folder <calisma>/butce/P/in/missing > 'Konumları kaydet ve yenile' > wait, close the window (sample folder without 'Ekim 2026 - Dosya 4.xlsx'); on Genel durum scroll to 'OPEX / şirket cirosu'; then Bölüm analizi > 'OPEX / ciro oranı'. Case B (fresh page): same with <calisma>/butce/P/in/blank or <calisma>/butce/F/S2/maliyet.
Look for: Case A: KPI cards '—' but 'Gerçekleşen OPEX / ciro 14,46%', 'Bütçe OPEX / ciro 12,44%', 'Bütçeye göre iyileşme -16,30%' (clean sample: 19,36 / 18,24 / -6,14); table 'Direktörlük Genel Toplamı 14,46%' with no Toplama, Paketleme, Yükleme rows. Case B: 17,74% with subtitle 'Seçili bölümlerin gideri ÷ şirket cirosu · Ocak–Ekim 2026'; header says '12/12 bölüm'; no text near the card names the excluded department (Giriş).
Fix: Show '—' like the other cards, or label it '9/12 bölüm, eksik: Toplama, Paketleme, Yükleme'.
Source: P C1, F C3

### M3 · Blocker · Decision-maker
Claim: In the Excel report made with a missing cost file, Pano and Gider Seçim Paneli show partial totals as results without naming the missing departments, while Yönetici Özeti in the same file leaves the totals blank.
Repro: http://localhost:8101/demo/?pyodide=http%3A%2F%2Flocalhost%3A8101%2Fpyodide%2F (TR) · 1280×900 · fresh page, wait for data · Kaynaklar > second 'Gözat' (Maliyet dosyaları klasörü) > choose folder <calisma>/butce/P/in/missing > 'Konumları kaydet ve yenile' > wait, close the window; Rapor oluştur ↗ > 'Raporları oluştur', wait, download the files; open Direktorluk_Genel_…xlsx in LibreOffice/Excel with recalculation; compare sheets Pano, Gider Seçim Paneli, Yönetici Özeti.
Look for: Pano E4:E8 filled: Gerçekleşen 2.576.611.600,75; Bütçe 2.345.792.317,24; +230.819.283,51; 9,84% 'Aleyhte' (clean sample closes at 0,25%); bölüm table has 9 rows. Gider Seçim Paneli row Toplam 2.576.611.600,75. Yönetici Özeti B5:B9 empty. No warning naming the missing departments on Pano.
Fix: When a closing source is missing, show a red banner with the department names on Pano / Gider Seçim Paneli and blank the totals.
Source: only P (C2)

### M4 · Blocker · Daily user
Claim: 'Açıklama yükle' overwrites an explanation the user typed by hand, and the result message does not mention any replacement; it only gives the number loaded.
Repro: http://localhost:8101/demo/?pyodide=http%3A%2F%2Flocalhost%3A8101%2Fpyodide%2F (TR) · 1280×900 · fresh page, wait for data · 1. '＋ Açıklama ekle' on item 1 (Yerleştirme · Ücret giderleri), type 'BENIM YORUMUM', 'Açıklamayı kaydet'. 2. Sapma öncelikleri > 'Açıklama yükle' > <calisma>/butce/girdi/aciklama/Aciklama_Ornek_Mudurluk_02.xlsx. 3. Back to Genel durum.
Look for: Dialog: '6 bölüm–gider açıklaması yüklendi.' with no word about replacing; item 1 now reads 'Sentetik örnek: Yerleştirme ücret gideri sapması incelenecek.'; 'BENIM YORUMUM' is gone.
Fix: Ask '1 mevcut açıklama değişecek: üzerine yaz / koru', keep existing by default and report the count replaced.
Source: only P (C3)

### M5 · Blocker · Daily user / first-time visitor / bilingual user
Claim: In the demo, refreshing the page or clicking the English / Türkçe button discards explanations, uploaded files, the saved selection and saved views without a warning, although the app confirmed each with 'kaydedildi'.
Repro: http://localhost:8101/demo/?pyodide=http%3A%2F%2Flocalhost%3A8101%2Fpyodide%2F (TR) · 1280×900 · fresh page, wait for data · Case A: 1. '＋ Açıklama ekle', type 'DIL TESTI', save. 2. Filter month to Ekim only, 'Seçimi kaydet'. 3. Çalışma merkezi > Kayıtlı görünümler > name + save. 4. Press F5, wait for load. Case B (fresh page): repeat steps 1-2, go to Sapma öncelikleri, click 'English', wait for load. For uploaded files: before reloading also do Kaynaklar > second 'Gözat' (Maliyet dosyaları klasörü) > choose folder <calisma>/butce/F/S1/maliyet > 'Konumları kaydet ve yenile' > wait, close the window.
Look for: Before: toasts 'Açıklama kaydedildi.', 'Ortak seçimler ve yerel tablo kapsamları kaydedildi.' After A: '＋ Açıklama ekle' is back, '0 kayıtlı açıklama', period Ocak–Ekim, Kayıtlı görünüm list empty. After B: the app opens on Overview with 'January–October 2026' and '＋ Add explanation'; 'DIL TESTI' is nowhere. No beforeunload or confirm dialog event in either case. Kaynaklar dialog says 'Konumları bir kez kaydedin; sonraki açılışlarda hatırlanır.'
Fix: Persist in the browser (IndexedDB), or say 'yalnız bu sekmede' in the toast and warn before unload; switch language in place or carry the state over.
Source: P C4, P C5, F C23

### M6 · Blocker · Field expert
Claim: The Personel page draws a 2026 budget for 'Personel 3' and 'Personel 4' although the source files have no budget for them, with no note on screen.
Repro: http://localhost:8101/demo/?pyodide=http%3A%2F%2Flocalhost%3A8101%2Fpyodide%2F (TR) · 1280×900 · fresh page, wait for data · Open Personel. Compare with the 'Ekim 2026 - Dosya *.xlsx' workbooks in <calisma>/butce/girdi/maliyet, department sheets, cells EZ62:FK63 (budget of Personel 3 and 4) and EZ60:FK61 (Personel 1 and 2).
Look for: EZ62 and EZ63 are empty in all 12 departments; EZ60 summed over departments is 1116. The screen draws '2026 Bütçe' 1.116, 1.112, … on all four charts, with no note that rows 3 and 4 were filled.
Fix: Show no budget, or mark the series 'bütçe kaynakta yok; Personel 1 bütçesi kullanıldı'.
Source: only P (C6)

### M7 · Major · Daily analyst
Claim: One department with missing cost cells blanks the totals and the overrun ranking for all 12 departments, including the budget total although the budget is complete.
Repro: http://localhost:8101/demo/?pyodide=http%3A%2F%2Flocalhost%3A8101%2Fpyodide%2F (TR) · 1440×900 · fresh page, wait for data · Kaynaklar > second 'Gözat' (Maliyet dosyaları klasörü) > choose folder <calisma>/butce/F/S2/maliyet > 'Konumları kaydet ve yenile' > wait, close the window ('Ekim 2026 - Dosya 1.xlsx', sheet Giriş: EI88 blank, EI80='yok', EI86 text); open Genel durum, Detay durum, Sapma öncelikleri, Bölüm analizi.
Look for: Genel durum: Bütçe tutarı '—', Gerçekleşen '—'. Sapma öncelikleri: 'Eksik gider/bütçe verisi nedeniyle sıralama oluşturulmadı.' Bölüm analizi budget total is 3.440,94.
Fix: Keep the complete budget figure, show a partial actual labelled '11/12 bölüm', rank the remaining departments, list the missing cells.
Source: only F (C2)

### M8 · Major · First-time / daily user
Claim: Refreshing sources when 9 of 12 departments have no file ends in a success message that does not mention the missing departments.
Repro: http://localhost:8101/demo/?pyodide=http%3A%2F%2Flocalhost%3A8101%2Fpyodide%2F (TR) · 1440×900 · fresh page, wait for data · Kaynaklar > second 'Gözat' (Maliyet dosyaları klasörü) > choose folder <calisma>/butce/F/S3/maliyet > 'Konumları kaydet ve yenile' > wait, close the window (only Ekim Dosya 1 and 2) but read the result dialog before closing it; then Genel durum and Çalışma merkezi.
Look for: Dialog: 'Kaynak yolları ayar Excel’ine kaydedildi ve tüm eşleştirmeler yeniden okundu.' with no mention of missing departments. Genel durum then reads '12/12 bölüm' and 'Gerçekleşen OPEX / ciro 4,28%'. Çalışma merkezi: Beklenen 12, Okunan 3, İncelenecek 99.
Fix: State in the result dialog '3/12 bölüm okundu; eksik: …' with a link to Kontrol merkezi, and show '3/12' in the header.
Source: only F (C5)

### M9 · Major · Decision-maker
Claim: For a division whose source file is missing, the report's Yönetici Özeti states 0 material variances and 0 consecutive unfavourable lines instead of 'no data'.
Repro: http://localhost:8101/demo/?pyodide=http%3A%2F%2Flocalhost%3A8101%2Fpyodide%2F (TR) · 1280×900 · fresh page, wait for data · Kaynaklar > second 'Gözat' (Maliyet dosyaları klasörü) > choose folder <calisma>/butce/P/in/missing > 'Konumları kaydet ve yenile' > wait, close the window; Rapor oluştur ↗ > 'Raporları oluştur', wait, download the files; open Mudurluk_03_Sevkiyat_…xlsx > Yönetici Özeti.
Look for: B5:B12 empty, B13 '0 / 30 kontrol doğrulandı', B15 '0 kalem (0 aleyhte)', B18 '0 kalem'.
Fix: Show 'Veri yok' and put 'Kapanış kaynağı eksik' at the top.
Source: only P (C16)

### M10 · Major · Daily user
Claim: The report window says only 'İşlem tamamlandı.' when a cost file is missing; it does not mention the open issues before or after creation.
Repro: http://localhost:8101/demo/?pyodide=http%3A%2F%2Flocalhost%3A8101%2Fpyodide%2F (TR) · 1280×900 · fresh page, wait for data · Kaynaklar > second 'Gözat' (Maliyet dosyaları klasörü) > choose folder <calisma>/butce/P/in/missing > 'Konumları kaydet ve yenile' > wait, close the window; note 'İncelenecek konu' in Çalışma merkezi; Rapor oluştur > read the window > 'Raporları oluştur' > read the result.
Look for: Çalışma merkezi shows 33 'İncelenecek konu'; the report window text has no mention of them before or after.
Fix: Show '33 açık konu var: yine de oluştur?' in the report window.
Source: only P (C17)

### M11 · Major · Field expert
Claim: A budget typing error (one cell ×10) flips the result from over budget to under budget and the control screens report no problem, although the budget total row in the same source sheet no longer matches its lines.
Repro: http://localhost:8101/demo/?pyodide=http%3A%2F%2Flocalhost%3A8101%2Fpyodide%2F (TR) · 1280×900 · fresh page, wait for data · Note the 'Bütçe − gerçekleşen' card with sample data; Kaynaklar > second 'Gözat' (Maliyet dosyaları klasörü) > choose folder <calisma>/butce/P/in/budtot > 'Konumları kaydet ve yenile' > wait, close the window (Giriş!FI65 multiplied by 10, total FI92 left as is, in 'Ekim 2026 - Dosya 1.xlsx'); read the cards; Çalışma merkezi; Doğrulama ve revizyonlar.
Look for: 'Bütçe − gerçekleşen 40,54 · güncel bütçenin altında' (sample: -8,44 · aşıldı); 'İncelenecek konu 0'; 'Seçili kapsamda kaynak uyarısı veya dip toplam farkı bulunmadı.'
Fix: Check budget lines against the sheet's own total row and flag the cell.
Source: only P (C9)

### M12 · Major · Decision-maker / variance expert
Claim: The same variance has opposite signs in different places: between table and detail window on screen, and between sheets of one report workbook.
Repro: http://localhost:8101/demo/?pyodide=http%3A%2F%2Flocalhost%3A8101%2Fpyodide%2F (TR) · 1440×900 · fresh page, wait for data · 1. Detay durum > + Personel Giderleri; read row Ücret giderleri, then click it. 2. Genel durum > 'Kaynak kalemleri aç' on item 1; compare with the Yerleştirme row in Bölüm analizi. 3. Rapor oluştur ↗ > 'Raporları oluştur', wait, download the files; in Direktorluk_Genel compare Yönetici Özeti B7 with Genel Özet F18, and the variance labels in Giderler, Gider Seçim Paneli, Pano, Önemli Sapmalar, Trend, Yıl Sonu Tahmini, Hacim ve Birim Maliyet.
Look for: 1: row 'Bütçe − gerçekleşen -2,07', '-0,25%'; window 'Sapma (gerçekleşen − bütçe) 2.069.708 · 0,25% · Aleyhte'. 2: window '17.608.464 · 20,54%' while the row shows -20,54%. 3: Yönetici Özeti 'Gerçekleşen − bütçe (TL)' = 8.444.410,18; Genel Özet 'Bütçe − gerçekleşen (TL)' = -8.444.410,18. Giderler and Gider Seçim Paneli follow the second sign; Pano, Önemli Sapmalar, Trend, Yıl Sonu and Hacim the first.
Fix: Use one formula, sign and label everywhere (or only 'aleyhte / lehte' with absolute values).
Source: P C10, F C9, F C10

### M13 · Major · Decision-maker
Claim: Inside one row of the report sheet Genel Özet, the amount and the percent of the same variance have opposite signs (also in Giderler).
Repro: http://localhost:8101/demo/?pyodide=http%3A%2F%2Flocalhost%3A8101%2Fpyodide%2F (TR) · 1280×900 · fresh page, wait for data · Rapor oluştur ↗ > 'Raporları oluştur', wait, download the files; open Direktorluk_Genel > Genel Özet, rows Lojistik Direktörlüğü and Yerleştirme; same columns in Giderler. Compare Yerleştirme in the app's Bölüm analizi.
Look for: F18 'Bütçe − gerçekleşen' -8.444.410,18 but G18 'Bütçe aşım oranı' +0,25%; Yerleştirme -71.842.533,64 and +20,54%. The app table shows -20,54% for the same cell.
Fix: Give both the same basis and sign.
Source: only P (C11)

### M14 · Major · Reviewer / controller
Claim: A previous-month comment still marked 'Kontrol bekliyor' is counted as 'Açıklandı' in the division report's Önemli Sapmalar sheet.
Repro: http://localhost:8101/demo/?pyodide=http%3A%2F%2Flocalhost%3A8101%2Fpyodide%2F (TR) · 1440×900 · fresh page, wait for data · 1. 'Önceki ayın yorumlarını getir' > 'Önceki ayın açıklamalı dosyalarını seç': <calisma>/butce/girdi/onceki_yorumlar/Onceki_2026_09_Mudurluk_01.xlsx and <calisma>/butce/girdi/onceki_yorumlar/Onceki_2026_09_Mudurluk_02.xlsx. 2. Do not approve. 3. Rapor oluştur ↗ > 'Raporları oluştur', wait, download the files. 4. Open the Mudurluk_02_Depolama file with recalculation.
Look for: Önemli Sapmalar row Stok Yönetimi / Yan Haklar: column K = 'Açıklandı' (formula =IF(LEN(TRIM(Giderler!…))>0,"Açıklandı","Açıklama gerekli")), while Giderler!M9 starts '[Kontrol bekliyor — önceki dönemden]' and Açıklama Durumu says 'Kontrol bekliyor'.
Fix: Return 'Kontrol bekliyor' when the text carries the draft tag.
Source: only F (C11)

### M15 · Major · Daily analyst
Claim: If a line's budget changes after a comment was written, the comment is missing from the report while the bulk dialog says it is kept and the amounts are the same.
Repro: http://localhost:8101/demo/?pyodide=http%3A%2F%2Flocalhost%3A8101%2Fpyodide%2F (TR) · 1440×900 · fresh page, wait for data · 1. Sapma öncelikleri > 'Açıklama yükle' > <calisma>/butce/girdi/aciklama/Aciklama_Ornek_Mudurluk_01.xlsx; note the '… kayıtlı açıklama' counter. 2. Kaynaklar > second 'Gözat' (Maliyet dosyaları klasörü) > choose folder <calisma>/butce/F/S1/maliyet > 'Konumları kaydet ve yenile' > wait, close the window (Giriş Ücret October budget +2.000.000). 3. 'Açıklamaları toplu düzenle' > Durum: Tümü. 4. Rapor oluştur ↗ > 'Raporları oluştur', wait, download the files; open Mudurluk_01_Mal Kabul.
Look for: Dialog, Giriş / Ücret giderleri: 'Bu dönem açıklaması korunuyor … Aynı ay kümesi / Tutarlar aynı … Bütçe: 72,48 M TL' (70,48 before). Report Giderler!H7 is empty and the comment is absent from Açıklama Durumu. The counter drops by one (17 to 16 was seen with more comments loaded) with no message.
Fix: Mark it 'Tutar değişti, yeniden doğrula', list it after the refresh, and keep it in the report with that tag.
Source: only F (C12)

### M16 · Major · Division manager / analyst
Claim: Comments typed on a group total row or the TOPLAM row of a division file are dropped at merge and the result does not mention them.
Repro: http://localhost:8101/demo/?pyodide=http%3A%2F%2Flocalhost%3A8101%2Fpyodide%2F (TR) · 1440×900 · fresh page, wait for data · 1. Rapor oluştur ↗ > 'Raporları oluştur', wait, download the files. 2. In the downloaded Mudurluk_04_Operasyon Destek file type 'GRUP SATIRINA YAZILDI' in Giderler!H6 (Grup toplamı), 'TOPLAM SATIRINA YAZILDI' in H38 (TOPLAM) and any other text in H7; save. 3. Sapma öncelikleri > 'Rapor açıklamalarını birleştir' with the general report and all four division files (the edited one included) > 'Açıklamaları birleştir'. 4. Search every sheet of the merged file. (An edited division file is also at <calisma>/butce/F/mrg/m4.xlsx; the unedited report set at <calisma>/butce/F/r1/.)
Look for: H7's text is in 'Alt Gider Açıklamaları'; the two other texts occur nowhere; dialog says 'İşlem tamamlandı.'
Fix: Carry them as group/total comments, or list the ignored cells in the result; lock those cells in the division file.
Source: only F (C13)

### M17 · Major · Daily analyst
Claim: Merging is refused until every division's file is present, and the message lists departments, not the missing divisions.
Repro: http://localhost:8101/demo/?pyodide=http%3A%2F%2Flocalhost%3A8101%2Fpyodide%2F (TR) · 1440×900 · fresh page, wait for data · 1. Rapor oluştur ↗ > 'Raporları oluştur', wait, download the files. 2. Sapma öncelikleri > 'Rapor açıklamalarını birleştir' with the general report and only the Mudurluk_02_Depolama and Mudurluk_04_Operasyon Destek files > 'Açıklamaları birleştir'.
Look for: Toast: 'Müdürlük dosyası eksik. Kapsanmayan bölümler: Giriş, Paketleme, Tartım, Toplama, Yükleme, İade Kabul'. No output file.
Fix: Allow a partial merge marked 'Bekleniyor: Mal Kabul, Sevkiyat', and name divisions in the message.
Source: only F (C14)

### M18 · Major · Directorate reader
Claim: In the directorate file all rows of Önemli Sapmalar say 'Müdürlük dosyalarında açıklanır', even when the comment is in the same workbook.
Repro: http://localhost:8101/demo/?pyodide=http%3A%2F%2Flocalhost%3A8101%2Fpyodide%2F (TR) · 1440×900 · fresh page, wait for data · 1. Sapma öncelikleri > 'Açıklama yükle' > <calisma>/butce/girdi/aciklama/Aciklama_Ornek_Mudurluk_02.xlsx. 2. Rapor oluştur ↗ > 'Raporları oluştur', wait, download the files. 3. Direktorluk_Genel > Önemli Sapmalar column K and 'Alt Gider Açıklamaları'. 4. Optionally merge the general and four division files and look again in the merged file.
Look for: K = 'Müdürlük dosyalarında açıklanır' in all 150 rows, including K4 (Yerleştirme / Ücret), while 'Alt Gider Açıklamaları' contains a comment for Yerleştirme.
Fix: Put the comment text or 'Açıklandı / Açıklama yok' in K.
Source: only F (C15)

### M19 · Major · Budget expert / bilingual user
Claim: The Bütçe Değişimi / Budget Changes sheet labels the September-file version of the 2026 budget as 'Önceki yıl bütçesi' / 'Previous year budget'.
Repro: http://localhost:8101/demo/?pyodide=http%3A%2F%2Flocalhost%3A8101%2Fpyodide%2F (TR) · 1440×900 · fresh page, wait for data · Kaynaklar > second 'Gözat' (Maliyet dosyaları klasörü) > choose folder <calisma>/butce/F/S1/maliyet > 'Konumları kaydet ve yenile' > wait, close the window (or <calisma>/butce/P/in/budget: Giriş Ücret budget +5 M in Oct, Nov, Dec of the October file); Rapor oluştur ↗ > 'Raporları oluştur', wait, download the files; Direktorluk_Genel > 'Bütçe Değişimi', title, P4:Q5, Z4:AA4. Repeat with &lang=en added to the URL for 'Budget Changes'.
Look for: Title 'Bütçe değişimi: 2026-09 → 2026-10 kapanış dosyası'; headers 'Önceki yıl bütçesi | Güncel yıl bütçesi'. With F/S1: P5 = 341.742.131,48, Q5 = 338.041.305,37; the first equals 'Yıllık bütçe 2026' of Giriş in 'Yıl Sonu Tahmini' of a report made from the sample data.
Fix: Rename to '2026 bütçesi (Eylül dosyası)' / '2026 bütçesi (Ekim dosyası)'.
Source: P C26, F C16

### M20 · Major · Field expert
Claim: In Bütçe Değişimi the column headed 'Değişen ay' holds the number of changed months, not a month.
Repro: http://localhost:8101/demo/?pyodide=http%3A%2F%2Flocalhost%3A8101%2Fpyodide%2F (TR) · 1280×900 · fresh page, wait for data · Kaynaklar > second 'Gözat' (Maliyet dosyaları klasörü) > choose folder <calisma>/butce/P/in/budget > 'Konumları kaydet ve yenile' > wait, close the window (Giriş Ücret budget changed in Oct, Nov, Dec); Rapor oluştur ↗ > 'Raporları oluştur', wait, download the files; Direktorluk_Genel > Bütçe Değişimi Y4:Y5. Repeat from a fresh page with <calisma>/butce/P/in/zerobud (change in all months).
Look for: Y5 = 3 although the changed months are 10, 11, 12; with zerobud it shows 12.
Fix: Header 'Değişen ay sayısı', or list 'Eki, Kas, Ara'.
Source: only P (C27)

### M21 · Major · Cost accountant / HR cost
Claim: 'Seçili aylar toplamı' on Personel adds monthly headcounts together.
Repro: http://localhost:8101/demo/?pyodide=http%3A%2F%2Flocalhost%3A8101%2Fpyodide%2F (TR) · 1440×900 · fresh page, wait for data · Personel > 'Seçili aylar toplamı'; compare with the monthly view.
Look for: Personel 1: 11.028 (monthly values about 1.099–1.103); Personel 3: 13.197 (monthly 1.316–1.325); Personel 4: 14.285; unit 'Birim: adet'.
Fix: Show the period average or closing-month headcount; if a sum is needed call it 'adam-ay'.
Source: P C20, F C17

### M22 · Major · Cost accountant
Claim: Rent (Kira) is split into a volume effect and a unit cost effect like a fully volume-driven cost.
Repro: http://localhost:8101/demo/?pyodide=http%3A%2F%2Flocalhost%3A8101%2Fpyodide%2F (TR) · 1440×900 · fresh page, wait for data · Detay durum > + Tesis Giderleri > click Kira.
Look for: 'Hacim etkisi 2.729.746 TL · işlem adedi farkından', 'Birim maliyet etkisi -2.315.804'; total variance 413.942 TL.
Fix: Allow a fixed/variable flag (or variable %) per line; for fixed lines report only a spending variance.
Source: only F (C18)

### M23 · Major · Division manager
Claim: A division 35,4 million TL over budget is reported with 'Önemli sapma 0 kalem', because a line must pass both 1.000.000 TL and 10%.
Repro: http://localhost:8101/demo/?pyodide=http%3A%2F%2Flocalhost%3A8101%2Fpyodide%2F (TR) · 1440×900 · fresh page, wait for data · Rapor oluştur ↗ > 'Raporları oluştur', wait, download the files; open Mudurluk_04_Operasyon Destek: Yönetici Özeti, Önemli Sapmalar, Giderler.
Look for: Yönetici Özeti B7 = 35.396.274,86; B8 = 5,30%; B15 = '0 kalem (0 aleyhte)'; tables 'Yok'; Önemli Sapmalar!A2 'Önemlilik eşiğini aşan sapma yok.' Teknik Hizmetler / Ücret is 3,24 million over.
Fix: Add an absolute-only limit (e.g. ≥ 3 million regardless of %) and, when nothing passes, list the five largest overruns anyway.
Source: only F (C19)

### M24 · Major · Controller
Claim: The 1.000.000 TL materiality threshold is the same for one month and for ten, so an October-only report flags no unfavourable variance although 78 lines are over budget.
Repro: http://localhost:8101/demo/?pyodide=http%3A%2F%2Flocalhost%3A8101%2Fpyodide%2F (TR) · 1440×900 · fresh page, wait for data · 1. Filters: only Ekim. 2. Genel durum: read 'Tüm aşımlar'. 3. Rapor oluştur ↗ > 'Raporları oluştur', wait, download the files, with only October as the report months; open Direktorluk_Genel > Yönetici Özeti B15:B16 and Trend. (The same labels in English: add &lang=en.)
Look for: Screen 'Tüm aşımlar (78)'. B15: 3 lines, 0 unfavourable ('Material variances: 3 lines (0 unfavourable)' in EN); B16 threshold '≥ 1.000.000 TL ve ≥ %10'. Largest October overrun is Sayım / Ücret 0,84 million (11,41%). Trend uses a monthly limit of 83.333 TL.
Fix: Scale the threshold with the number of months, or set separate monthly and cumulative limits.
Source: only F (C20)

### M25 · Major · Controller / decision-maker
Claim: The report says 'Uyarı sayısı 96' for the same data for which the app shows 'İncelenecek konu 0' and '0 kaynak uyarısı'.
Repro: http://localhost:8101/demo/?pyodide=http%3A%2F%2Flocalhost%3A8101%2Fpyodide%2F (TR) · 1440×900 · fresh page, wait for data · Read Çalışma merkezi and Doğrulama ve revizyonlar with sample data; Rapor oluştur ↗ > 'Raporları oluştur', wait, download the files; Direktorluk_Genel > Yönetici Özeti B13:B14 and Kontrol ve Revizyon rows 146–241.
Look for: Screen: 0 and 0. Excel: B14 = 96, next to '110 / 110 kontrol doğrulandı'. Rows 146–241 repeat 'Ardışık dosya eksik. Bu kapanış için revizyon karşılaştırması yapılamadı.' (12 departments × 8 closes).
Fix: Use one count of actionable warnings; collapse the revision-history gap into one note.
Source: P C14, F C21

### M26 · Major · Decision-maker
Claim: The report's warning count goes down when a whole cost file is missing: 96 with complete data, 75 without the file.
Repro: http://localhost:8101/demo/?pyodide=http%3A%2F%2Flocalhost%3A8101%2Fpyodide%2F (TR) · 1280×900 · fresh page, wait for data · Rapor oluştur ↗ > 'Raporları oluştur', wait, download the files; read Direktorluk_Genel > Yönetici Özeti B14. Then Kaynaklar > second 'Gözat' (Maliyet dosyaları klasörü) > choose folder <calisma>/butce/P/in/missing > 'Konumları kaydet ve yenile' > wait, close the window; create reports again; read B14 in Direktorluk_Genel and in Mudurluk_03_Sevkiyat.
Look for: 96, then 75; the Sevkiyat file says 3.
Fix: Separate 'eksik kapanış kaynağı' from informational notes.
Source: only P (C15)

### M27 · Major · Manager receiving the report
Claim: Formula cells in the report workbooks are saved without a stored result, so Pano and Gider Seçim Paneli read as empty in anything that does not recalculate.
Repro: http://localhost:8101/demo/?pyodide=http%3A%2F%2Flocalhost%3A8101%2Fpyodide%2F (TR) · 1440×900 · fresh page, wait for data · Rapor oluştur ↗ > 'Raporları oluştur', wait, download the files; load Direktorluk_Genel with openpyxl data_only=True and read Pano!E4:E9, B12:E21, B24:E29, C32:F43 and Gider Seçim Paneli (or check the sheet XML for <v>); also Önemli Sapmalar column K in a division file. Do not resave the file first.
Look for: The formula cells return None (no cached value); workbook has calcPr fullCalcOnLoad="1".
Fix: Write the calculated values into the cache (<v>) together with the formulas.
Source: P C21, F C8

### M28 · Major · Daily user
Claim: The Pano filter cells accept any text or an impossible pair and then show 0 with 'Bütçede' and no message.
Repro: http://localhost:8101/demo/?pyodide=http%3A%2F%2Flocalhost%3A8101%2Fpyodide%2F (TR) · 1280×900 · fresh page, wait for data · Rapor oluştur ↗ > 'Raporları oluştur', wait, download the files; in Direktorluk_Genel set Pano!B4 to 'Mal Kabul' and B5 to 'Yerleştirme' and recalculate (LibreOffice/Excel); separately type 'Depo' in B4. Read the data validation of B4:B6 and of Gider Seçim Paneli.
Look for: E4=0, E5=0, E8 'Bütçede'; no message. Data validation on B4:B6 has the error alert off (showErrorMessage=0), unlike Gider Seçim Paneli.
Fix: Switch the alert on and show 'Seçim uyuşmuyor' when no row matches.
Source: only P (C22)

### M29 · Major · Decision-maker / Excel reporting expert
Claim: In the report, month columns of 'Bütçe - Bölüm', 'Bütçe - Müdürlük', 'Bütçe - Direktörlük' and 'Trend' have no width set and their amounts display as ###.
Repro: http://localhost:8101/demo/?pyodide=http%3A%2F%2Flocalhost%3A8101%2Fpyodide%2F (TR) · 1440×900 · fresh page, wait for data · Rapor oluştur ↗ > 'Raporları oluştur', wait, download the files; open Direktorluk_Genel in Excel or LibreOffice without resizing: 'Bütçe - Bölüm' C5:N16, 'Bütçe - Müdürlük', 'Bütçe - Direktörlük', 'Trend' C8:N8; also 'Bütçe Değişimi' C:Q and AC:AN. Or export to PDF. Inspect <cols> in the sheet XML.
Look for: Cells show ###. 'Bütçe - Bölüm' <cols> defines only columns 1–2 (widths 30/24); C5 = 29.052.988,80 with format #,##0.00 in a default 8,43 column. Trend C8 = -68.471.965 (format #,##0), <cols> has nothing for columns 3–14.
Fix: Set width 16–18 for month and total columns, or show million TL with 2 decimals.
Source: P C12, F C6, F C7

### M30 · Major · Excel user
Claim: In Genel Özet, Giderler and Birim Maliyet the amount columns are 62 characters wide because the full month list is repeated in every header, so about two amount columns fit on a screen.
Repro: http://localhost:8101/demo/?pyodide=http%3A%2F%2Flocalhost%3A8101%2Fpyodide%2F (TR) · 1440×900 · fresh page, wait for data · Rapor oluştur ↗ > 'Raporları oluştur', wait, download the files; open Direktorluk_Genel > Genel Özet, Giderler, Birim Maliyet at 100% zoom; read column widths and header cells.
Look for: Width of C:H = 62; C1 = 'Önceki yıl gerçekleşen (TL)\nOcak, Şubat, Mart, Nisan, Mayıs, Haziran, Temmuz, Ağustos, Eylül, Ekim 2025'. Giderler has 48 such columns. Yıl Sonu Tahmini writes 'Ocak–Ekim 2026' in width 22.
Fix: Use 'Ocak–Ekim 2026' everywhere and width about 18–20.
Source: P C13, F C27

### M31 · Major · Manager printing the report
Claim: Only Yönetici Özeti has a print setup; the directorate workbook prints on 143 pages and the Depolama workbook on 88, with one amount column per page on sheets such as Genel Özet.
Repro: http://localhost:8101/demo/?pyodide=http%3A%2F%2Flocalhost%3A8101%2Fpyodide%2F (TR) · 1440×900 · fresh page, wait for data · Rapor oluştur ↗ > 'Raporları oluştur', wait, download the files; convert Direktorluk_Genel and Mudurluk_02_Depolama to PDF in LibreOffice (Letter), or print preview the whole workbook; read pageSetup of each sheet.
Look for: 143 and 88 pages; only sheet 1 has landscape and fit-to-width; Genel Özet takes 7 pages (5–11 in the Depolama file) with one data column each.
Fix: Landscape, fit to 1 page wide, A4, repeated header rows and column A, print areas on every visible sheet.
Source: P C13 (print part), F C26

### M32 · Major · Daily analyst
Claim: After saving new sources, 'Hesap nasıl oluştu?' does not open and says the source files have changed, although they were just refreshed.
Repro: http://localhost:8101/demo/?pyodide=http%3A%2F%2Flocalhost%3A8101%2Fpyodide%2F (TR) · 1440×900 · fresh page, wait for data · 1. Kaynaklar: choose maliyet folder <calisma>/butce/girdi/maliyet, control file <calisma>/butce/girdi/Kontrol.xlsx and index file <calisma>/butce/girdi/Endeks_2026_10.xlsx. 2. 'Konumları kaydet ve yenile', wait, close. 3. Çalışma merkezi > 'Hesap nasıl oluştu?'. 4. Kaynaklar > 'Yalnız kaynakları yenile', then try step 3 again.
Look for: Step 3: toast 'Kaynak dosyaları değişmiş; hesap izini açmadan önce kaynakları yenileyin.'; dialog does not open. After step 4 it opens.
Fix: Store the file fingerprint after 'kaydet ve yenile' as well.
Source: only F (C22)

### M33 · Major · Daily user
Claim: During report creation and merging the dialog shows no progress and the button is not disabled.
Repro: http://localhost:8101/demo/?pyodide=http%3A%2F%2Flocalhost%3A8101%2Fpyodide%2F (TR) · 1440×900 · fresh page, wait for data · Rapor oluştur ↗ > 'Raporları oluştur'; look at the screen about 6 s later while it is still running. Same with Sapma öncelikleri > 'Rapor açıklamalarını birleştir' > 'Açıklamaları birleştir' (general report and all four division files chosen), at about 9 s.
Look for: The form is unchanged and its button enabled; the page behind is greyed. The busy text ('Tarayıcıda hesaplanıyor… 15–40 saniye…', .demo-busy) is in the DOM but covered by the open dialog.
Fix: Show spinner, step and a disabled button inside the dialog.
Source: only F (C24)

### M34 · Major · Daily user
Claim: One unreadable workbook stops the source load with the raw English message 'File is not a zip file', which does not name the file.
Repro: http://localhost:8101/demo/?pyodide=http%3A%2F%2Flocalhost%3A8101%2Fpyodide%2F (TR) · 1440×900 · fresh page, wait for data · Case A: Kaynaklar > second 'Gözat' (Maliyet dosyaları klasörü) > choose folder <calisma>/butce/P/in/corrupt > 'Konumları kaydet ve yenile' > wait, close the window (extra text file named 'Ekim 2026 - Dosya 6.xlsx'). Case B (fresh page): Kaynaklar > 'Ciro ve tutar kontrol dosyası' Gözat > <calisma>/butce/F/S3/bozuk.xlsx > 'Konumları kaydet ve yenile' > wait (a CSV renamed).
Look for: Dialog and toast: 'File is not a zip file' and nothing else. Case A: the old sample figures stay on screen with status 'Güncel'.
Fix: 'Ekim 2026 - Dosya 6.xlsx okunamadı (Excel dosyası değil); diğer dosyalar okundu.'
Source: P C32, F C25

### M35 · Major · Daily user
Claim: Running 'Açıklamaları birleştir' with nothing chosen gives a raw library error and the form fields disappear.
Repro: http://localhost:8101/demo/?pyodide=http%3A%2F%2Flocalhost%3A8101%2Fpyodide%2F (TR) · 1280×900 · fresh page, wait for data · Sapma öncelikleri > 'Rapor açıklamalarını birleştir' > 'Açıklamaları birleştir' at once.
Look for: 'openpyxl does not support file format, please check you can open it with Excel first. Supported formats are: …'; the input fields are gone and the window must be reopened.
Fix: Check the fields first: 'Genel raporu seçin.'
Source: only P (C33)

### M36 · Major · Daily analyst
Claim: A blank cost cell is not listed with its sheet and address in Kontrol merkezi; only a missing total is reported, located at Kontrol.xlsx D18.
Repro: http://localhost:8101/demo/?pyodide=http%3A%2F%2Flocalhost%3A8101%2Fpyodide%2F (TR) · 1440×900 · fresh page, wait for data · Case A: Kaynaklar > second 'Gözat' (Maliyet dosyaları klasörü) > choose folder <calisma>/butce/P/in/blank > 'Konumları kaydet ve yenile' > wait, close the window (Giriş!EI67 empty in 'Ekim 2026 - Dosya 1.xlsx'); Çalışma merkezi > Kontrol merkezi; Doğrulama ve revizyonlar. Case B (fresh page): same with <calisma>/butce/F/S2/maliyet (Giriş: EI88 blank, EI80='yok', EI86 text).
Look for: A: Dosya 'Kontrol.xlsx', Konum 'D18'; '0 kaynak uyarısı'; neither sheet Giriş nor EI67 is named. B: three rows only (EI86 converted, EI80 counted blank, the dip toplam row); no row for EI88 (Giriş / Kira / Ekim).
Fix: Add a row per blank cell in the closing scope: 'Ekim 2026 - Dosya 1.xlsx › Giriş › EI67 boş (Fazla Mesai, Ekim)', linked from the 'toplam boş bırakıldı' banner.
Source: P C35, F C4

### M37 · Major · Controller / daily user
Claim: Kontrol merkezi gives D18 as the location of every control-total mismatch, whatever month or department is wrong.
Repro: http://localhost:8101/demo/?pyodide=http%3A%2F%2Flocalhost%3A8101%2Fpyodide%2F (TR) · 1440×900 · fresh page, wait for data · Case A: Kaynaklar > second 'Gözat' (Maliyet dosyaları klasörü) > choose folder <calisma>/butce/P/in/mismatch > 'Konumları kaydet ve yenile' > wait, close the window (Giriş!EI65=50000000); Çalışma merkezi > Kontrol merkezi. Case B (fresh page): Kaynaklar > second 'Gözat' (Maliyet dosyaları klasörü) > choose folder <calisma>/butce/F/S1/maliyet > 'Konumları kaydet ve yenile' > wait, close the window; Kaynaklar > 'Ciro ve tutar kontrol dosyası' Gözat > <calisma>/butce/F/S1/Kontrol.xlsx > 'Konumları kaydet ve yenile' > wait (CG29 raised by 500.000); Kontrol merkezi. Open the control file and read D18, CG18, CG25, CG29 (clean copy: <calisma>/butce/girdi/Kontrol.xlsx).
Look for: A: row 'Ürün Kabul Toplamı 2026-10 … Konum D18'; the compared value is in Kontrol!CG25. B: Sayım 2026-10 → 'D18' though the changed cell is CG29; Ürün Kabul Toplamı also D18. D18 is the January 2020 date header.
Fix: Give the exact cell (Kontrol!CG29) and the source-side cells.
Source: P C36, F C51

### M38 · Major · Daily user / controller
Claim: Kontrol merkezi prints differences unformatted, including 'Fark TL: None' when the total is missing.
Repro: http://localhost:8101/demo/?pyodide=http%3A%2F%2Flocalhost%3A8101%2Fpyodide%2F (TR) · 1440×900 · fresh page, wait for data · Case A: Kaynaklar > second 'Gözat' (Maliyet dosyaları klasörü) > choose folder <calisma>/butce/P/in/missing > 'Konumları kaydet ve yenile' > wait, close the window (or <calisma>/butce/P/in/blank, <calisma>/butce/F/S2/maliyet); Çalışma merkezi > Kontrol merkezi. Case B (fresh page): Kaynaklar > second 'Gözat' (Maliyet dosyaları klasörü) > choose folder <calisma>/butce/F/S1/maliyet > 'Konumları kaydet ve yenile' > wait, close the window; Kaynaklar > 'Ciro ve tutar kontrol dosyası' Gözat > <calisma>/butce/F/S1/Kontrol.xlsx > 'Konumları kaydet ve yenile' > wait; Kontrol merkezi.
Look for: A: 'Kaynak dip toplamı eksik · Fark TL: None'. B: 'Veri doğrulanamadı: tutar farklı · Fark TL: -827688.85'.
Fix: Format as -827.688,85 and show '—' or drop the difference when it cannot be computed.
Source: P C34, F C52

### M39 · Major · Field expert
Claim: Zero transactions in a month with normal cost give no finding, and the department disappears from the unit cost table, changing the division total.
Repro: http://localhost:8101/demo/?pyodide=http%3A%2F%2Flocalhost%3A8101%2Fpyodide%2F (TR) · 1280×900 · fresh page, wait for data · Note Birim maliyet 'Mal Kabul Toplamı' with sample data; Kaynaklar > second 'Gözat' (Maliyet dosyaları klasörü) > choose folder <calisma>/butce/P/in/neg > 'Konumları kaydet ve yenile' > wait, close the window (Giriş!EI64=0, EI60=-76 in 'Ekim 2026 - Dosya 1.xlsx'); Çalışma merkezi; Birim maliyet.
Look for: 'İncelenecek konu' list empty; no Giriş row; 'Mal Kabul Toplamı' 44,95 instead of 48,90. Only a collapsed list 'Hesaba alınmayan bölümler' mentions it.
Fix: Warn 'Giriş 2026-10 işlem adedi 0' and note the missing department under the table.
Source: only P (C37)

### M40 · Major · Field expert
Claim: A negative headcount in the source is added up without a warning.
Repro: http://localhost:8101/demo/?pyodide=http%3A%2F%2Flocalhost%3A8101%2Fpyodide%2F (TR) · 1280×900 · fresh page, wait for data · Note Personel 1 October with sample data; Kaynaklar > second 'Gözat' (Maliyet dosyaları klasörü) > choose folder <calisma>/butce/P/in/neg > 'Konumları kaydet ve yenile' > wait, close the window (Giriş!EI60=-76); Personel page; Çalışma merkezi > Kontrol merkezi.
Look for: Personel 1 October drops from 1.099 to 950; Kontrol merkezi: no finding.
Fix: Reject negative headcount and transaction counts with the cell address.
Source: only P (C38)

### M41 · Major · Field expert
Claim: A company revenue of 2,057 TL instead of 2,057 billion TL for October is accepted without a warning and changes the headline OPEX ratio.
Repro: http://localhost:8101/demo/?pyodide=http%3A%2F%2Flocalhost%3A8101%2Fpyodide%2F (TR) · 1280×900 · fresh page, wait for data · Kaynaklar > 'Ciro ve tutar kontrol dosyası' Gözat > <calisma>/butce/P/in/x/Kontrol_kucuk.xlsx > 'Konumları kaydet ve yenile' > wait (Kontrol!CG19=2.057); Genel durum; Çalışma merkezi.
Look for: 'Gerçekleşen OPEX / ciro 21,89%', 'Önceki yıla göre iyileşme -20,19%' (sample OPEX / ciro: 19,36%); 'İncelenecek konu 0'.
Fix: Warn when a month differs from the average by more than, say, 50%.
Source: only P (C39)

### M42 · Major · Daily user
Claim: When the closing month's revenue cell is empty, the app says to choose the revenue file although it is chosen, and the control center lists no problem.
Repro: http://localhost:8101/demo/?pyodide=http%3A%2F%2Flocalhost%3A8101%2Fpyodide%2F (TR) · 1280×900 · fresh page, wait for data · Kaynaklar > 'Ciro ve tutar kontrol dosyası' Gözat > <calisma>/butce/P/in/x/Kontrol_bosciro.xlsx > 'Konumları kaydet ve yenile' > wait (CG19 empty); Genel durum; Çalışma merkezi > Kontrol merkezi. Also (fresh page): Filtreleri aç > Yıl: only 2020.
Look for: '… Ciro kontrol dosyasını Kaynaklar adımında seçin.'; Kontrol merkezi empty. The same text appears for year 2020, whose revenue is in the file.
Fix: '2026-10 cirosu boş (Kontrol!CG19)'.
Source: only P (C40)

### M43 · Major · Daily user
Claim: The filter strip says '12/12 bölüm' although the division filter has reduced the scope to 3 departments; the line below says '3 bölüm'.
Repro: http://localhost:8101/demo/?pyodide=http%3A%2F%2Flocalhost%3A8101%2Fpyodide%2F (TR) · 1440×900 · fresh page, wait for data · Filtreleri aç > Müdürlük: Temizle, then tick only Mal Kabul (or only Depolama). Then untick all divisions.
Look for: 'Etkin dönem: Ocak–Ekim 2026 · 12/12 bölüm · … Daraltılan: Müdürlük: 1/4' and just below '3 bölüm · 2026 · …'. With no division ticked it still says 12/12 above '0 bölüm'.
Fix: Count departments after all filters: '3/12 bölüm'.
Source: P C18, F C38

### M44 · Major · Daily user
Claim: Filter lists are not linked: with only Depolama chosen, the Bölüm, Müdürlük altı and Lokasyon lists still show other divisions' entries ticked, and an impossible pair gives an empty page.
Repro: http://localhost:8101/demo/?pyodide=http%3A%2F%2Flocalhost%3A8101%2Fpyodide%2F (TR) · 1280×900 · fresh page, wait for data · Filtreleri aç > Müdürlük: leave only Depolama; look at the Bölüm, Müdürlük altı and Lokasyon lists; then leave only Kuzey Kampüs in Lokasyon.
Look for: Giriş, Tartım … Kalite all remain checked; then the page shows 'Seçime uygun bölüm ve dönem yok.'
Fix: Hide or grey out options outside the chosen division.
Source: only P (C19)

### M45 · Major · Budget analyst
Claim: Selecting 2025 and 2026 together adds the two years into one 'Gerçekleşen tutar' on Genel durum and Detay durum instead of showing them side by side.
Repro: http://localhost:8101/demo/?pyodide=http%3A%2F%2Flocalhost%3A8101%2Fpyodide%2F (TR) · 1440×900 · fresh page, wait for data · Filters: Ay only Ekim, Yıl 2025 and 2026. Genel durum and Detay durum.
Look for: 'Gerçekleşen tutar 666,61' (2025: 308,54; 2026: 358,07). Detay durum shows 300,63 for Personel and '—' for budget and variance.
Fix: Show one column per year plus change in TL and %.
Source: only F (C41)

### M46 · Major · Budget analyst / manager
Claim: The cost screens and the report's Yönetici Özeti give no prior-year variance in money: Genel durum has only the OPEX ratio, and Bölüm analizi with two years shows both amounts without a change column.
Repro: http://localhost:8101/demo/?pyodide=http%3A%2F%2Flocalhost%3A8101%2Fpyodide%2F (TR) · 1440×900 · fresh page, wait for data · Genel durum default; then Filters Yıl 2025+2026 and Bölüm analizi; check the other cost pages; then (fresh page) Rapor oluştur ↗ > 'Raporları oluştur', wait, download the files and read Yönetici Özeti rows 5–18.
Look for: Bölüm analizi headers: '2025 Gerçekleşen | 2026 Gerçekleşen | 2026 Bütçe | Bütçe − gerçekleşen | Sapma %'. No year-on-year column; no prior-year figure in Yönetici Özeti rows 5–18.
Fix: Add 'Önceki yıl' and 'Değişim (TL, %)' to the KPI row, tables and Yönetici Özeti.
Source: only F (C42)

### M47 · Major · Daily user
Claim: Search on Sapma öncelikleri finds nothing when typed without Turkish letters, and with no match it says 'Seçimde bütçe aşımı yok.'
Repro: http://localhost:8101/demo/?pyodide=http%3A%2F%2Flocalhost%3A8101%2Fpyodide%2F (TR) · 1440×900 · fresh page, wait for data · Sapma öncelikleri, search box: 'yerlestirme'; then 'zzz'; then 'yerleştirme'.
Look for: First two: 0 rows and 'Seçimde bütçe aşımı yok.'; 'yerleştirme' gives 26; without a search there are 234 records.
Fix: Match ş/s, ı/i, ğ/g; message '"yerlestirme" için sonuç yok'.
Source: P C41, F C50

### M48 · Major · Daily user
Claim: Escape (or ×) closes the explanation window and discards typed text without asking.
Repro: http://localhost:8101/demo/?pyodide=http%3A%2F%2Flocalhost%3A8101%2Fpyodide%2F (TR) · 1440×900 · fresh page, wait for data · Sapma öncelikleri (or Genel durum) > '＋ Açıklama ekle', type 'yarım', press Escape, open it again. Repeat with ×.
Look for: Window closes with no confirm; the text box is empty on reopening.
Fix: Ask when the text has changed, or keep the draft.
Source: P C42, F C47

### M49 · Major · Daily user
Claim: Sapma öncelikleri refers to a setting that is not in the app: 'Ayarlar › Rapor › Karşılaştırma bütçesi'.
Repro: http://localhost:8101/demo/?pyodide=http%3A%2F%2Flocalhost%3A8101%2Fpyodide%2F (TR) · 1440×900 · fresh page, wait for data · Sapma öncelikleri, note under 'Bütçe aşımı ve açıklamalar'; then look for 'Ayarlar' in the menu, in Çalışma merkezi > Tablo düzeni, and in the Rapor rows of <calisma>/butce/girdi/Ayarlar.xlsx.
Look for: No 'Ayarlar' menu; Rapor has only onemlilik_tutari, onemlilik_orani, ozet_kalem_sayisi, arsiv_saklama_adedi.
Fix: Add a visible 'Güncel / İlk bütçe' selector and link to it, or remove the sentence.
Source: P C44, F C45

### M50 · Major · Bilingual user
Claim: An English report uses Turkish names for departments, divisions and cost lines, while the English screen shows them in English.
Repro: http://localhost:8101/demo/?pyodide=http%3A%2F%2Flocalhost%3A8101%2Fpyodide%2F&lang=en (EN) · 1280×900 · fresh page, wait for data · Create report (language English), wait, download; open Direktorluk_Genel > Executive Summary, Dashboard, Expenses; compare with the Overview.
Look for: 'Depolama · Yerleştirme · Ücret giderleri' in the file vs 'Storage · Put-away · Wages' on the Overview.
Fix: Use the same translation table in the report.
Source: only P (C23)

### M51 · Major · Bilingual user
Claim: Chart titles in the English report are Turkish.
Repro: http://localhost:8101/demo/?pyodide=http%3A%2F%2Flocalhost%3A8101%2Fpyodide%2F&lang=en (EN) · 1280×900 · fresh page, wait for data · Create report (language English), download; Direktorluk_Genel sheets Dashboard and Trend (or xl/charts/chart1-3.xml).
Look for: 'Aylık gerçekleşen ve bütçe (TL)', 'Gider grubu: gerçekleşen − bütçe (TL)', 'Kapsam toplamı: aylık sapma (TL)'.
Fix: Translate chart titles.
Source: only P (C24)

### M52 · Major · Bilingual user
Claim: In the English UI several result, error and banner messages are Turkish.
Repro: http://localhost:8101/demo/?pyodide=http%3A%2F%2Flocalhost%3A8101%2Fpyodide%2F&lang=en (EN) · 1280×900 · fresh page, wait for data · 1. Create report, wait. 2. Sources: closing month 13 (then 11), Save. 3. Import explanations with <calisma>/butce/girdi/Kontrol.xlsx. 4. Bring last month's comments with <calisma>/butce/girdi/onceki_yorumlar/Onceki_2026_09_Mudurluk_01.xlsx. 5. Read the bottom banner.
Look for: 'İşlem tamamlandı. Kaydedilen klasör: …'; 'Geçersiz kaynak kapanışı.'; 'Seçilen kapanışta okunabilir gerçekleşen veri yok.'; 'Rapor kimliği yok: Kontrol.xlsx … Kaynaklar veya Rapor oluştur düğmesiyle yeniden deneyebilirsiniz.'; '… geçmiş yorum getirildi; …'; banner 'Sentetik veri' and 'Gizlilik'.
Fix: Translate server-side messages and banner strings.
Source: P C25, F C53

### M53 · Major · Decision-maker / designer
Claim: The monthly budget–actual chart cuts off the closing month (October) inside a horizontal scroller at 1280 and 1440 px.
Repro: http://localhost:8101/demo/?pyodide=http%3A%2F%2Flocalhost%3A8101%2Fpyodide%2F (TR) · 1440×900 · fresh page, wait for data · Genel durum, scroll to 'Aylık bütçe ve gerçekleşen'; then Personel charts. Repeat at 1280×900.
Look for: 1440: x labels end at 'Eyl', October values cut ('3'). 1280: last visible month is Ağu (cut), container (.chart.wide) scrollWidth 640 vs clientWidth 501. Personel charts stop at May (1280) / July (1440). No visible scroll hint.
Fix: Fit 12 months in the card width, or scroll to the last month by default; scroll only for several years.
Source: P C31, F C33

### M54 · Major · Phone user
Claim: At phone width the language switch and 'Doğrulama ve revizyonlar' are not available, although a warning banner sends the user to the latter.
Repro: http://localhost:8101/demo/?pyodide=http%3A%2F%2Flocalhost%3A8101%2Fpyodide%2F (TR) · 390×844 · press 'Demoyu başlat', wait for data · Look for 'English' and 'Doğrulama ve revizyonlar', including in any menu. For the banner: Kaynaklar > second 'Gözat' (Maliyet dosyaları klasörü) > choose folder <calisma>/butce/P/in/mismatch > 'Konumları kaydet ve yenile' > wait, close the window.
Look for: #auditBtn and .lang-switch have a 0×0 box / are not visible, with no other entry point; the banner text says 'Doğrulama ve revizyonlar bölümünde … inceleyin.'
Fix: Put both in the phone header or a menu, and make the banner a link.
Source: P C28, F C29

### M55 · Major · Phone user
Claim: At 390 px Genel durum scrolls sideways because of the chart axis range buttons.
Repro: http://localhost:8101/demo/?pyodide=http%3A%2F%2Flocalhost%3A8101%2Fpyodide%2F (TR) · 390×844 · press 'Demoyu başlat', wait for data · Genel durum, scroll to 'Dikey aralık'.
Look for: document.documentElement.scrollWidth = 461, clientWidth = 390; '↓' and 'Sıfırla' lie outside the card.
Fix: Let the button row wrap, or hide the controls on small screens.
Source: P C29, F C30

### M56 · Major · Phone user
Claim: At 390 px the first button in Çalışma merkezi ('1 · Kaynakları seç / yenile') is cut off at the left edge of the window.
Repro: http://localhost:8101/demo/?pyodide=http%3A%2F%2Flocalhost%3A8101%2Fpyodide%2F (TR) · 390×844 · press 'Demoyu başlat', wait for data · Open Çalışma merkezi.
Look for: Left border and part of the text lie outside the dialog and cannot be scrolled to.
Fix: flex-wrap, full-width buttons.
Source: only P (C30)

### M57 · Major · Phone user
Claim: Bar chart labels on a phone are about 5 px high.
Repro: http://localhost:8101/demo/?pyodide=http%3A%2F%2Flocalhost%3A8101%2Fpyodide%2F (TR) · 390×844 · press 'Demoyu başlat', wait for data · Sapma öncelikleri > 'En büyük 10 bütçe aşımı'.
Look for: getBoundingClientRect().height of the first svg text = 5 px (nominal 12px).
Fix: Render labels at fixed size, label above the bar on narrow screens.
Source: only F (C31)

### M58 · Major · Phone user / decision-maker
Claim: On a phone the Detay durum and Sapma öncelikleri tables show the name column and a cut-off first number; variance is off-screen with no scroll hint.
Repro: http://localhost:8101/demo/?pyodide=http%3A%2F%2Flocalhost%3A8101%2Fpyodide%2F (TR) · 390×844 · press 'Demoyu başlat', wait for data · Open Detay durum, then Sapma öncelikleri.
Look for: Visible text ends at '1.082,' / '3.449,'; Bütçe, Sapma and Durum are outside the box.
Fix: Narrow and freeze the name column, show variance first or use cards.
Source: only F (C32)

### M59 · Major · Keyboard user
Claim: Keyboard focus goes back to <body> after changing page, expanding a group or ticking a filter.
Repro: http://localhost:8101/demo/?pyodide=http%3A%2F%2Flocalhost%3A8101%2Fpyodide%2F (TR) · 1440×900 · fresh page, wait for data · 1. Tab to a left menu item, press Enter. 2. Detay durum: focus a '＋', press Enter. 3. Open the filters, press Space on a month. Read document.activeElement after each, once rendering is done.
Look for: activeElement is BODY in all three cases.
Fix: Restore focus to the same control after re-render; on page change move it to the h1.
Source: only F (C28)

### M60 · Minor · Daily user
Claim: Saving an empty explanation is confirmed with 'Açıklama kaydedildi.' though nothing is stored.
Repro: http://localhost:8101/demo/?pyodide=http%3A%2F%2Flocalhost%3A8101%2Fpyodide%2F (TR) · 1440×900 · fresh page, wait for data · Sapma öncelikleri > '＋ Açıklama ekle' > 'Açıklamayı kaydet' without typing.
Look for: Window closes, toast 'Açıklama kaydedildi.'; counter stays '0 kayıtlı açıklama' and the button stays '＋ Açıklama ekle'.
Fix: Disable save while empty; offer 'Sil' / say 'Açıklama silindi' when clearing one.
Source: P C43, F C48

### M61 · Minor · Daily analyst
Claim: 'Açıklamaları toplu düzenle' cannot edit this month's comments: they are hidden by default and read-only under 'Tümü'.
Repro: http://localhost:8101/demo/?pyodide=http%3A%2F%2Flocalhost%3A8101%2Fpyodide%2F (TR) · 1440×900 · fresh page, wait for data · Sapma öncelikleri: add two comments > 'Açıklamaları toplu düzenle'; then Durum: Tümü.
Look for: Default view: 'Bu görünümde kayıt yok.' with '… mevcut açıklama' count. Under Tümü their textareas and checkboxes are disabled.
Fix: Make them editable, or rename the button 'Önceki ay taslaklarını incele'.
Source: only F (C46)

### M62 · Minor · Daily analyst
Claim: Comments vanish from the screen when the month selection changes, with no hint that others exist.
Repro: http://localhost:8101/demo/?pyodide=http%3A%2F%2Flocalhost%3A8101%2Fpyodide%2F (TR) · 1440×900 · fresh page, wait for data · Sapma öncelikleri > 'Açıklama yükle' > <calisma>/butce/girdi/aciklama/Aciklama_Ornek_Mudurluk_01.xlsx (Ocak–Ekim); select only Ekim; then select Ocak–Ekim again.
Look for: With only Ekim: '0 kayıtlı açıklama' and only '＋ Açıklama ekle' buttons; the count returns when switching back.
Fix: Show '… açıklama başka ay kümesinde (Ocak–Ekim)' with a copy option.
Source: only F (C49)

### M63 · Minor · Daily user
Claim: With all months selected the filter banner says Ocak–Aralık 2026 while the content is Ocak–Ekim.
Repro: http://localhost:8101/demo/?pyodide=http%3A%2F%2Flocalhost%3A8101%2Fpyodide%2F (TR) · 1440×900 · fresh page, wait for data · Filters > Ay > Tümü; Genel durum.
Look for: 'Etkin dönem: Ocak–Aralık 2026' above '… Ağustos, Eylül, Ekim' and 'Etkin dönem: Ocak–Ekim 2026' in the first card.
Fix: Use the effective period in both places.
Source: only F (C39)

### M64 · Minor · Daily user
Claim: The banner says 'güncel bütçeyle karşılaştırma' for a year that has no budget.
Repro: http://localhost:8101/demo/?pyodide=http%3A%2F%2Flocalhost%3A8101%2Fpyodide%2F (TR) · 1440×900 · fresh page, wait for data · Filters > Yıl: only 2024 (or 2025 and 2026 together).
Look for: 'Etkin dönem: Ocak–Ekim 2024 · 12/12 bölüm · güncel bütçeyle karşılaştırma' above 'Seçili yılın bütçesi bu kaynakta bulunmuyor; bütçe alanları boş.'
Fix: Show 'bütçe yok' for these selections.
Source: only F (C40)

### M65 · Minor · Analyst
Claim: Prior-year comparison is missing on screen for years other than the budget year although the earlier year's data is loaded.
Repro: http://localhost:8101/demo/?pyodide=http%3A%2F%2Flocalhost%3A8101%2Fpyodide%2F (TR) · 1440×900 · fresh page, wait for data · Filters > Yıl: only 2024; Genel durum and Birim maliyet; check that 2023 is in the year filter. Then (fresh page) Rapor oluştur ↗ > 'Raporları oluştur', wait, download the files with Rapor yılı 2025 and read Direktorluk_Genel > Genel Özet row 18.
Look for: 'Önceki yıla göre iyileşme —'; Birim maliyet has a single column '2024 Gerçekleşen BM'. The 2025 report's Genel Özet row 18 has 2.731.027.959,03 for 2024.
Fix: Compute year-on-year for any year with a predecessor.
Source: only F (C43)

### M66 · Minor · Analyst
Claim: On İşlem adedi with Kasım selected, the Bütçe card is '—' while the table below shows the budget.
Repro: http://localhost:8101/demo/?pyodide=http%3A%2F%2Flocalhost%3A8101%2Fpyodide%2F (TR) · 1440×900 · fresh page, wait for data · Case A: Filters > Ay: only 11 Kasım; İşlem adedi. Case B (fresh page): tick 11 Kasım in addition to Ocak–Ekim.
Look for: Card 'Bütçe · İşlem Adedi —'; table row Bütçe: 7.584.000 (A), last column 75.504.000 (B).
Fix: Show the known budget in both; blank only the actual and variance.
Source: P C48, F C44

### M67 · Minor · Daily analyst
Claim: A report for a year without budget is produced without a warning, and its summary is nearly empty.
Repro: http://localhost:8101/demo/?pyodide=http%3A%2F%2Flocalhost%3A8101%2Fpyodide%2F (TR) · 1440×900 · fresh page, wait for data · Rapor oluştur ↗ > Rapor yılı 2025 > 'Raporları oluştur'; download; Direktorluk_Genel > Yönetici Özeti and Genel Özet.
Look for: No warning in the dialog. Yönetici Özeti: B6–B8 and B10–B12 blank, 'Bütçe yılı dışında' in B9, B18, A22, A26; 'Veri kontrolü 110 / 110'. Prior-year total (2.731.027.959,03) is in Genel Özet but not in the summary.
Fix: Warn in the dialog, and switch the summary to a prior-year comparison for such years.
Source: only F (C59)

### M68 · Minor · Auditor
Claim: The screen shows a budget unit cost for division and directorate totals; the report leaves those cells empty.
Repro: http://localhost:8101/demo/?pyodide=http%3A%2F%2Flocalhost%3A8101%2Fpyodide%2F (TR) · 1280×900 · fresh page, wait for data · Birim maliyet: read 'Mal Kabul Toplamı' and 'Direktörlük Genel Toplamı' budget values; Rapor oluştur ↗ > 'Raporları oluştur', wait, download the files; Direktorluk_Genel > Birim Maliyet N5, N9, N13, N17, N18; also 'Hacim ve Birim Maliyet' F5:I5.
Look for: Screen 44,57 and 50,66; the report cells are empty.
Fix: Fill the same values.
Source: only P (C49)

### M69 · Minor · Auditor
Claim: The merged report ('Direktorluk_Aciklamali') lacks the sheet 'Açıklama Durumu' that the general report has.
Repro: http://localhost:8101/demo/?pyodide=http%3A%2F%2Flocalhost%3A8101%2Fpyodide%2F (TR) · 1280×900 · fresh page, wait for data · 1. Sapma öncelikleri > 'Açıklama yükle' > <calisma>/butce/girdi/aciklama/Aciklama_Ornek_Mudurluk_02.xlsx. 2. Rapor oluştur ↗ > 'Raporları oluştur', wait, download the files. 3. 'Rapor açıklamalarını birleştir' with the general and 4 division files. 4. Compare sheet lists.
Look for: 24 sheets vs 25; 'Açıklama Durumu' missing.
Fix: Keep the sheet.
Source: only P (C50)

### M70 · Minor · Auditor
Claim: The report's Girdi Kaydı lists the control and index files as 'control.xlsx' and 'index.xlsx', not under their own names.
Repro: http://localhost:8101/demo/?pyodide=http%3A%2F%2Flocalhost%3A8101%2Fpyodide%2F (TR) · 1440×900 · fresh page, wait for data · Read the file names in Kaynaklar; Rapor oluştur ↗ > 'Raporları oluştur', wait, download the files; Direktorluk_Genel > Girdi Kaydı rows 6–7.
Look for: B6 control.xlsx, B7 index.xlsx; Kaynaklar shows Kontrol.xlsx and Endeks_2026_10.xlsx.
Fix: Write the original file names (and path or hash).
Source: P C47, F C55

### M71 · Minor · Report reader
Claim: Internal codes, paths and a technical user name appear in the reports.
Repro: http://localhost:8101/demo/?pyodide=http%3A%2F%2Flocalhost%3A8101%2Fpyodide%2F (TR) · 1440×900 · fresh page, wait for data · 1. 'Önceki ayın yorumlarını getir' with <calisma>/butce/girdi/onceki_yorumlar/Onceki_2026_09_Mudurluk_01.xlsx and <calisma>/butce/girdi/onceki_yorumlar/Onceki_2026_09_Mudurluk_02.xlsx. 2. Rapor oluştur ↗ > 'Raporları oluştur', wait, download the files. 3. Mudurluk_02_Depolama > Giderler (M9) and Açıklama Durumu (incl. column J).
Look for: Giderler!M9 '[Kontrol bekliyor — önceki dönemden] 2026-09 · aylar:01,02,03,04,05,06,07,08,09'; Açıklama Durumu: '/yuklenen/<number>/Onceki_2026_09_Mudurluk_02.xlsx', 'web_user', a timestamp like '2026-12-15T22:57:03'.
Fix: 'Eylül 2026 kapanışı, Ocak–Eylül', plain file name, formatted date, a user name field.
Source: P C54 (web_user part), F C56

### M72 · Minor · Daily user
Claim: English words appear in the Turkish UI: run status 'done' and 'Dashboard kapsamı'.
Repro: http://localhost:8101/demo/?pyodide=http%3A%2F%2Flocalhost%3A8101%2Fpyodide%2F (TR) · 1280×900 · fresh page, wait for data · Make one report; Çalışma merkezi > intro line; Çalışma merkezi > Çalıştırma geçmişi.
Look for: The quoted words.
Fix: 'Tamamlandı', 'Ekran kapsamı'.
Source: only P (C54, remaining part)

### M73 · Minor · Daily user
Claim: The first report run lists all 13 source files under 'Değişen / kaldırılan kaynak' although nothing changed.
Repro: http://localhost:8101/demo/?pyodide=http%3A%2F%2Flocalhost%3A8101%2Fpyodide%2F (TR) · 1280×900 · fresh page, wait for data · Make one report > Çalışma merkezi > Çalıştırma geçmişi. Make a second report and look again.
Look for: First run: Ayarlar.xlsx, Kontrol.xlsx, Endeks_2026_10.xlsx and 10 cost files listed; the second run shows none.
Fix: Show 'ilk çalışma'.
Source: only P (C45)

### M74 · Minor · Daily user
Claim: With the untouched sample all 12 departments are listed as 'Eklendi … kontrol edilmeli', while the same window says 'İncelenecek konu 0'.
Repro: http://localhost:8101/demo/?pyodide=http%3A%2F%2Flocalhost%3A8101%2Fpyodide%2F (TR) · 1280×900 · fresh page, wait for data · Çalışma merkezi > Eşleştirme değişiklikleri.
Look for: 12 rows 'Kaynak sayfası ve eşleştirmesi kontrol edilmeli'; 'İncelenecek konu 0'.
Fix: Treat the first load as the base, or count it.
Source: only P (C46)

### M75 · Minor · Bilingual user
Claim: The English version writes thresholds with Turkish number separators, and English reports keep Turkish file names.
Repro: http://localhost:8101/demo/?pyodide=http%3A%2F%2Flocalhost%3A8101%2Fpyodide%2F&lang=en (EN) · 1280×900 · fresh page, wait for data · 'Open source lines' on item 1 of the Overview; Create report (language English), download; Executive Summary B16, B18; file names.
Look for: 'Materiality threshold ≥ TL 1.000.000 and ≥ 10%' next to '85,744,364'; '≥ TL 83.333 per month'. Files: 'Mudurluk_01_Mal Kabul_2026-10_Aylar_01-02-…xlsx'.
Fix: 1,000,000 / 83,333, and English file names for English reports.
Source: P C51, F C54

### M76 · Minor · Bilingual user
Claim: The English calculation trace has an untranslated word and a wrong plural.
Repro: http://localhost:8101/demo/?pyodide=http%3A%2F%2Flocalhost%3A8101%2Fpyodide%2F&lang=en (EN) · 1280×900 · fresh page, wait for data · Overview > 'Open source lines' on item 1 > 'Calculation trace'.
Look for: 'Ekim 2026 - Dosya 3.xlsx (kapanış 2026-10)'; '1 departments × 1 years × months 1, 2, …'.
Fix: '(close 2026-10)', '1 department × 1 year'.
Source: only P (C52)

### M77 · Minor · First-time visitor
Claim: 'Tablo düzeni' shows internal setting codes as labels and raw cell values.
Repro: http://localhost:8101/demo/?pyodide=http%3A%2F%2Flocalhost%3A8101%2Fpyodide%2F (TR) · 1440×900 · fresh page, wait for data · Çalışma merkezi > Tablo düzeni.
Look for: About 30 labels such as 'Maliyet / yil_satiri', 'ay_satiri', 'ilk_donem_sutunu', 'gerceklesen_araligi', 'butce_etiketi', 'onemlilik_orani', with empty value fields; cells 'BF59: 2020-01-01 00:00:00', 'BF65: 1873591.19'.
Fix: Readable labels ('Yıl satırı') with the code as secondary text, current values, Turkish date and number format.
Source: P C53, F C62

### M78 · Minor · Daily user
Claim: A browser user is told the report was saved in the server folder '/app/ciktilar/…' and is shown path fields for it.
Repro: http://localhost:8101/demo/?pyodide=http%3A%2F%2Flocalhost%3A8101%2Fpyodide%2F (TR) · 1440×900 · fresh page, wait for data · Rapor oluştur ↗: read the form; 'Raporları oluştur'; read the result. Then Sapma öncelikleri > 'Rapor açıklamalarını birleştir'.
Look for: 'Kaydedilen klasör: /app/ciktilar/Raporlar_…'; an editable 'Çıktı klasörü /app/ciktilar'; 'her satıra bir tam dosya yolu' in the merge window.
Fix: In the demo say 'Dosyaları aşağıdan indirin' and hide path fields.
Source: P C55, F C58 (path part)

### M79 · Minor · Daily user
Claim: The five report files must be downloaded one by one; there is no 'download all'.
Repro: http://localhost:8101/demo/?pyodide=http%3A%2F%2Flocalhost%3A8101%2Fpyodide%2F (TR) · 1440×900 · fresh page, wait for data · Rapor oluştur ↗ > 'Raporları oluştur', wait; look at the result window.
Look for: Five separate links only.
Fix: Add a ZIP link.
Source: P C56, F C58

### M80 · Minor · Archive user / auditor
Claim: Report file names are inconsistent: the general file has no closing month, the division files do, and the merged file has no period.
Repro: http://localhost:8101/demo/?pyodide=http%3A%2F%2Flocalhost%3A8101%2Fpyodide%2F (TR) · 1440×900 · fresh page, wait for data · Make a report and read the five file names; then 'Rapor açıklamalarını birleştir' with the general and four division files and read the merged name.
Look for: 'Direktorluk_Genel_2026_Aylar_01-…-10.xlsx' vs 'Mudurluk_01_Mal Kabul_2026-10_Aylar_…'; merged 'Direktorluk_Aciklamali_<date>_<time>_<number>.xlsx'.
Fix: Same pattern for all, no spaces: '2026-10_Direktorluk_Genel_Ocak-Ekim.xlsx', '…_Aciklamali'.
Source: P C60, F C57

### M81 · Minor · Daily analyst
Claim: Kontrol merkezi's 'Yapılacak işlem' column is outside the dialog at 1440 px.
Repro: http://localhost:8101/demo/?pyodide=http%3A%2F%2Flocalhost%3A8101%2Fpyodide%2F (TR) · 1440×900 · fresh page, wait for data · Çalışma merkezi > Kontrol merkezi. If the table has no rows with sample data, first Kaynaklar > second 'Gözat' (Maliyet dosyaları klasörü) > choose folder <calisma>/butce/F/S2/maliyet > 'Konumları kaydet ve yenile' > wait, close the window.
Look for: Visible headers end at 'Sorun'; 'Yapılacak işlem' exists in the DOM.
Fix: Merge file/sheet/location into one column so the action fits.
Source: only F (C61)

### M82 · Minor · Designer
Claim: Value labels on the monthly chart overlap each other and the axis.
Repro: http://localhost:8101/demo/?pyodide=http%3A%2F%2Flocalhost%3A8101%2Fpyodide%2F (TR) · 1440×900 · fresh page, wait for data · Genel durum, 'Aylık bütçe ve gerçekleşen'.
Look for: March prints 360,33 over 339,72; January's 344,94 overprints the axis label 340,97.
Fix: Label only the last month or on hover, or offset labels by series.
Source: only F (C34)

### M83 · Minor · Low-vision user
Claim: Budget labels on the Personel charts are dark text on blue bars with contrast about 1,9:1.
Repro: http://localhost:8101/demo/?pyodide=http%3A%2F%2Flocalhost%3A8101%2Fpyodide%2F (TR) · 1440×900 · fresh page, wait for data · Personel; look at 1.116 inside the bars; read the computed fill of the text and the bar.
Look for: Text fill rgb(52,81,98) on bar fill rgb(75,125,175); ratio 1,94 (needs 4,5).
Fix: White label in the bar, or place it above with a background.
Source: only F (C35)

### M84 · Minor · Screen-reader user
Claim: Charts have only generic accessible names, and the four charts on Personel share an identical one.
Repro: http://localhost:8101/demo/?pyodide=http%3A%2F%2Flocalhost%3A8101%2Fpyodide%2F (TR) · 1440×900 · fresh page, wait for data · Read the accessible name of the main svg elements on Genel durum and Personel.
Look for: Personel: four times 'Personel sütun ve bütçe çizgi grafiği'; Genel durum: 'Dönem çizgi grafiği' and twice 'Yatay çubuk grafik'.
Fix: Use the card title as the name and give a data table or summary.
Source: only F (C36)

### M85 · Minor · Screen-reader user
Claim: The expand buttons in the Detay durum table are all named only '＋' / '−'.
Repro: http://localhost:8101/demo/?pyodide=http%3A%2F%2Flocalhost%3A8101%2Fpyodide%2F (TR) · 1280×900 · fresh page, wait for data · Detay durum; accessible name of button.collapse.
Look for: Six buttons like <button class="collapse" data-group="Personel Giderleri" aria-expanded="false">＋</button>, no aria-label.
Fix: aria-label='Personel Giderleri alt kalemleri'.
Source: only P (C57)

### M86 · Minor · Screen-reader user
Claim: The dialog has no accessible name.
Repro: http://localhost:8101/demo/?pyodide=http%3A%2F%2Flocalhost%3A8101%2Fpyodide%2F (TR) · 1280×900 · fresh page, wait for data · Open any window; inspect <dialog id="modal"> and its computed accessible name.
Look for: No aria-label / aria-labelledby although h2#modalTitle exists.
Fix: aria-labelledby='modalTitle'.
Source: only P (C58)

### M87 · Minor · Designer
Claim: The fixed demo banner covers the lower half of the 'English' link at 1440×900 and hides it at 1024×768.
Repro: http://localhost:8101/demo/?pyodide=http%3A%2F%2Flocalhost%3A8101%2Fpyodide%2F (TR) · 1440×900 · fresh page, wait for data · Look at the bottom of the sidebar. Repeat at 1024×768.
Look for: 'English' is at top 853 px; the banner starts at about 866 px.
Fix: Add bottom padding equal to the banner height to sidebar and body; move the language switch to the top.
Source: only F (C37)

### M88 · Minor · Analyst
Claim: The hover 'trend' on Detay durum is a single dot with the default selection and covers the budget and variance columns.
Repro: http://localhost:8101/demo/?pyodide=http%3A%2F%2Flocalhost%3A8101%2Fpyodide%2F (TR) · 1440×900 · fresh page, wait for data · Detay durum, hover the actual amount 1.555,60; read the page text about the trend.
Look for: Popup with one point '2026' over the budget and variance columns; the page text promises the trend of the selected years.
Fix: Always draw the available years (2020–2026) and place the popup beside the table.
Source: only F (C63)

### M89 · Minor · Designer
Claim: Text columns are right-aligned in several tables.
Repro: http://localhost:8101/demo/?pyodide=http%3A%2F%2Flocalhost%3A8101%2Fpyodide%2F (TR) · 1440×900 · fresh page, wait for data · 'Önceki ayın yorumlarını getir' with <calisma>/butce/girdi/onceki_yorumlar/Onceki_2026_09_Mudurluk_01.xlsx; Kaynaklar > Tüm bölüm eşleştirmeleri; Sapma öncelikleri column 'Durum'.
Look for: Bölüm/alt gider, önceki yorum, Müdürlük, Direktörlük and Durum cells have computed text-align right.
Fix: Left-align text, right-align only numbers.
Source: only F (C60)

### M90 · Minor · Manager / daily user
Claim: Percent signs are written two ways on the same Turkish screen.
Repro: http://localhost:8101/demo/?pyodide=http%3A%2F%2Flocalhost%3A8101%2Fpyodide%2F (TR) · 1440×900 · fresh page, wait for data · Genel durum.
Look for: '(%20,54)' in the overrun sentences, '-0,25%' and '19,36%' in the cards.
Fix: Use %0,25 throughout in Turkish.
Source: P C59, F C64

### M91 · Minor · Daily user
Claim: All seven pages share one address and one title, so a view cannot be bookmarked and Back leaves the app.
Repro: http://localhost:8101/demo/?pyodide=http%3A%2F%2Flocalhost%3A8101%2Fpyodide%2F (TR) · 1440×900 · fresh page, wait for data · Click through the menu; compare location.href and document.title; press browser Back.
Look for: URL is identical on all pages; title stays 'Bütçe Sapması · Tarayıcı Demosu'.
Fix: Use #/detay style addresses and page titles.
Source: only F (C65)

### M92 · Minor · Manager printing the screen
Claim: There is no print layout: the menu, buttons, filters and demo banner are printed.
Repro: http://localhost:8101/demo/?pyodide=http%3A%2F%2Flocalhost%3A8101%2Fpyodide%2F (TR) · 1440×900 · fresh page, wait for data · Genel durum > print to PDF.
Look for: 4 pages; sidebar repeated on each, filter boxes and 'Dikey aralık' controls printed.
Fix: @media print: hide navigation, controls and banner; avoid breaks inside cards.
Source: only F (C66)

## Hypotheses (not for verification)
- Transactions are summed over departments that handle the same goods one after another (Giriş, Tartım, Yerleştirme …), so one parcel may be counted several times; is a division or directorate unit cost meaningful to the users? (P, F)
- "Personel 1–4" are unnamed source headings: can a user tell what the four groups are? (P, F)
- The index is the plain average of annual rates over the months, not cost-weighted. Is that the agreed method? (P, F)
- Year-end forecast: two forecasts (actual + remaining budget, and monthly average) are given without saying which should be the headline; seasonality is ignored in the second. (P, F)
- Is a favourable variance of 20% (Sevkiyat, all lines) treated as "needs explanation" in practice? The ranking shows overruns only. (P)
- Should personnel, like rent, be split into volume and unit cost effects, or treated as largely fixed? (P; rent itself is a candidate above)
- Merging "Ücret" and "Prim" under "Ücret giderleri": is the reader told on screen? (P)
- '###' in 'Yıl Sonu Tahmini'!F (width 16) appeared in LibreOffice; desktop Excel may just fit it. (F)
- Header cells have no font name in the file and render in a serif face in LibreOffice; desktop Excel was not available. (F)
- The missing cached values were seen in the file, not in Excel's Protected View itself. (F)
- In the October-only report the year-end lines (8,44 million over) sit beside "October −35,29 million, favourable" without a period label; could be read as a contradiction. (F)
- axe reported the sidebar numbers as low contrast (1,05–1,33); probably a false positive. (F)
- The mobile start screen uses informal address ("tarayıcına", "açman"), the rest formal ("tarayıcınızda"). (F)
- Eşleştirme değişiklikleri lists all 12 departments as "Eklendi" on first use: is the user expected to act? (F; the listing itself is a candidate above)
