# Verdicts · Destek Merkezi (verifier)

Checked 15 Ara 2026, 03:11–03:35 TR (UTC+3), Playwright Chromium headless, locale tr-TR, timezone Europe/Istanbul, a fresh context and a fresh "Örnek verilerle dene" workspace per candidate group, 1350x900 (phone 390x844). Scripts: `V/s/*.py`, page dumps: `V/pages/`, downloads: `V/dl/`, screenshots: `V/shots/` (all under /tmp/claude-0/review/destek/). The workspaces were created after 03:00 TR, so the 00:00–03:00 TR seed-time effects could not appear. Record numbers DST-0038+ are mine.
Print PDFs were made by capturing the DOM at the moment `window.print()` runs (the `.print-root` view) and rendering it with Chromium `page.pdf` on A4. This is not the browser's print dialog.

| ID | Verdict | Corrected claim (if Partly) / what you saw | Evidence |
|---|---|---|---|
| M1 | Reproduced | Fresh workspace, waited 3 min: DST-0007 still "Onay bekliyor · Otomatik onay süresi doldu · 8 gündür", "Son karar zamanı: 14 Ara 03:12" (already past), "Bekleyen onaylar 4", Parametreler "Hazırlanmış bildirim taslağı yok." After "Kuralları çalıştır": DST-0007 "Onaylandı Sistem onayı", inbox 3, DST-0004 draft appears. | V1: toast "Süresi dolan onaylar ve bildirim taslakları kontrol edildi."; history "Kurallar çalıştırıldı · 1 otomatik onay, 1 bildirim taslağı"; draft "Destek onayı için son gün · DST-0004" (s/e4.py M1) |
| M2 | Reproduced | DST-0028: "Sistem tarafından onaylandı" + "Karar: Emre · Sevkiyat · 15 Ara 03:13" + "Son karar zamanı: 20 Ara 09:30". DST-0013 is similar: "Karar: Ayşe · Toplama · 26 Kas 20:12", deadline 03 Ara. | V2: dl/rep5.xlsx Karar: DST-0028/0026 'Emre · Sevkiyat', DST-0013 'Ayşe · Toplama', DST-0008 'Derya · Mal Kabul' |
| M3 | Reproduced | Excel Karar is None for DST-0001, DST-0002 (Onaylandı) and DST-0005 (Reddedildi); the report's "Karar verilen" is 10+4+12=26, but the list holds 25 Onaylandı + 4 Reddedildi = 29 | V3: dl/rep5.xlsx; pages/rep4.txt |
| M4 | Reproduced | DST-0007 "Giriş 15 Ara 03:12" vs "Onaya gönderildi: 07 Ara 03:12"; DST-0004 "Onaya gönderildi: 08 Ara 15:12" vs Excel Girildi 2026-12-15 | V4: s/explore2.py output, dl/rep5.xlsx |
| M5 | Not testable here | Needs a record entered between 00:00 and 03:00 TR. All my workspaces were created after 03:10 TR, and no seed record has an entry time in that window. Every detail "Giriş" date matched the Excel "Girildi" (e.g. DST-0037 15 Ara 03:32 → 2026-12-15). | V5: s/k.py |
| M6 | Reproduced | Ayşe: home 2 vs badge/inbox 1. Emre: home 3 vs inbox 2. Derya: 2 vs 1. Okan: home "1 kayıt onay bekliyor", inbox "Sonuçlandırabileceğin bekleyen kayıt yok." | V6: s/e4.py M6 |
| M7 | Reproduced | `lang=en`, `<title>` "Destek Merkezi · Bölümler arası işgücü desteği takibi". Screen: "All bölüms (4)", "All müdürlüks (2)", "Bölüm level support", "Calendar · day and bölüm", header "BÖLÜM", "Bölüms" card. Form: "Supporting bölüm", "Receiving bölüm". Excel sheets "Bölüms", "Mismatched - bölüm", headers "Giver bölüm", "Receiver müdürlük", "Linked bölüm". PDF: "Giver bölüm", "Receiver bölüm". | V7: pages/en_*.txt, dl/en_all.xlsx, dl/en_all_print.pdf |
| M8 | Reproduced | The EN Activity log shows "Örnek çalışma alanı hazırlandı", "Tüm kayıtlar sentetiktir.", "Kayıt güncellendi; yeniden onaya gönderildi", "Destek onaya gönderildi" and "Excel/CSV içe aktarıldı" | V8: s/h.py "M8 EN hist" |
| M9 | Partly | In the EN Dashboard Excel, all sheet names ("Özet", "Dönemler", "Bölümler", "Destek matrisi") and the headers of the first three sheets are Turkish (Özet header "Bölüms"). The "Destek matrisi" corner header is English ("Giver \ Receiver"), so the file is not entirely Turkish. | V9: dl/en_dash.xlsx |
| M10 | Reproduced | (a) 16 Ara 06:00 → 17 Ara 12:00, Mola 0: "1 kişi · kişi başı 30:00 saat", toast sent, detail "Net süre 30:00", "0 dk mola"; Emre "Onayla" → "Destek onaylandı." with no confirmation; row "16 Ara · 06:00–12:00 (+1 gün)". (b) "kişi başı 13:00 saat" accepted. | V10: s/e2.py M10 (DST-0038) |
| M11 | Reproduced | 2099-12-31 accepted; row "31 Ara · 09:00–12:00 … Onay bekliyor" (no year); Veri ve kontroller lists "2099-12-31" | V11: s/e2.py M11 |
| M12 | Reproduced | Ece 15 Ara 13:00–15:00 → "Ece Yılmaz için 2026-12-15 tarihinde zaten destek kaydı var (DST-0001)." and the dialog stays open; 10:00–11:00 → "Personelin aynı saatlerde başka bir destek kaydı var." | V12: s/e1.py |
| M13 | Reproduced | Kesinleşen 23 → withdraw DST-0013 → "Destek geri çekildi.", Kesinleşen 22. DST-0008 Düzenle → "Bu tarih için giriş kapalı … Adminin dönem açması gerekiyor."; home still "Geçmiş dönem korumalı" | V13: s/e2.py M13 |
| M14 | Reproduced | DST-0030 Düzenle → Onaya gönder with no change → toast "Destek kaydı karşı bölüm onayına gönderildi.", "Onay bekliyor", Kesinleşen 23→22 | V14: s/e2.py M14 |
| M15 | Reproduced | Emre sees buttons "Uyumsuzluk nedeniyle iptal, Reddet, Onayla"; Onayla → "Destek onaylandı." immediately; detail "Onaylandı · Elle sonuçlandırıldı" + "Mert Kaya: İşe gelmediği gün destek kaydı" | V15: s/e2.py M15 |
| M16 | Reproduced | After withdrawal, DST-0028 shows "Geri çekildi · Demo Yönetici · 15 Ara 03:18 · test geri" together with "Karar: Emre · Sevkiyat · 15 Ara 03:18" and "Son karar zamanı: 20 Ara 09:30" | V16: s/e2.py M16 |
| M17 | Reproduced | `page.url` stays "http://127.0.0.1:8732/" on every screen and in the record dialog; after Raporlar + Personel raporu → English the H1 is "Workforce, in the right place."; reload → Overview; Back → about:blank; the search text is lost | V17: s/e5.py M17 |
| M18 | Reproduced | Printed list (A4 landscape): the last visible header is "Tür" followed by a cut "Du"; Durum values are cut to "On"/"Re"/"İpt"; Sınıf, Girildi, Karar and Gerekçe are missing | V18: dl/list_print.pdf, shots/print_list-1.png |
| M19 | Reproduced | 390 px: .detail-buttons spans x 111–643 inside .panel (overflow hidden, client 352); "Tümünü yazdır" at 517–643 is clipped; document scrollWidth 390 | V19: s/f3.py, shots/m19_390_rep2.png |
| M20 | Reproduced | DST-0006 09:00–15:00 "Planlanan · 15 dk mola", "Net süre 5:45"; Excel Mola 15, '5:45'; the new form defaults "Mola (dakika)" to 0 | V20: s/a.py, dl/rep5.xlsx, s/e3.py |
| M21 | Reproduced | Template rows ('1001','2026-12-15','Geldi','07:30','18:30','10:00'), ('1003','2026-12-15','Geldi',None,None,'03;30'), ('1002','2026-12-15','İzinli'), all str. Preview "0 hata", SÜRE 3,5. After saving, Selin "İşe geldi — 3,5 sa" (was 07:30–18:30) and DST-0003 "İşe gelmediği gün destek kaydı (İzinli)" | V21: dl/puantaj_tpl.xlsx, s/g4.py |
| M22 | Reproduced | Personel raporu columns have no hours; Bölüm raporu "Verilen/Alınan (kesinleşen), Destek veren kişi, Onay bekleyen, Reddedilen, İptal"; the Dashboard counts records and people only | V22: pages/rep3.txt, rep1.txt, Dashboard.txt |
| M23 | Reproduced | List B2 '2026-12-14 15:30', N2 '7:30', R2 '2026-12-15' are str with General format; report Özet "Ret oranı" '%13,8' and '1 / 1' are str; Dashboard Özet!L2 0.1379 with General format | V23: dl/rep5.xlsx, rep0.xlsx, dash.xlsx |
| M24 | Reproduced | List order: DST-0037 14 Ara, DST-0007…0001 15 Ara, DST-0035 12 Ara, DST-0030 8 Ara, DST-0028 7 Ara, DST-0036 12 Ara … DST-0019/0018 27 Kas, DST-0023 1 Ara, DST-0022 30 Kas, DST-0016 25 Kas, DST-0021 28 Kas; no sort control | V24: s/a.py listrows |
| M25 | Reproduced | History "Otomatik onay · DST-0007 · Demo Yönetici · 15 Ara 03:23"; Excel row DST-0007 Karar 'Sistem' | V25: s/e4.py M1, dl/m25.xlsx |
| M26 | Reproduced | İşlem geçmişi "1 işlem · Örnek çalışma alanı hazırlandı"; the list has Reddedildi, Geri çekildi and Sistem onayı records | V26: pages/İşlem_geçmişi.txt |
| M27 | Reproduced | Planlanan 12 Ara 09:00–12:00 accepted; Emre approves; row "Planlanan · Onaylandı"; Kesinleşen stays 23; Excel Sınıf 'Planlanan' | V27: s/e3.py M27, dl/m27.xlsx |
| M28 | Reproduced | Mismatch row "Bora Şahin: İşe gelmediği gün destek kaydı (Üİ) · Gerçekleşen 2 kişi"; the "İptal et" dialog "Uyumsuz desteği iptal et … hiçbir hesaba girmez" has only a reason field and no per-person option | V28: s/g5.py |
| M29 | Reproduced | Excel row DST-0038 Personel "Can Demir, Bora Şahin", Kişi 2; no Sicil among the 20 headers | V29: dl/m29.xlsx |
| M30 | Reproduced | After Emre rejects DST-0003: "İşe gelmediği gün 0", yet the row "DST-0003 … Açık · Reddedildi"; Dönem özeti "0 / 0"; Uyumsuz destekler "Açık 0" | V30: s/e4.py M30 |
| M31 | Reproduced | "10 satır okundu"; the selects offer "Aralık 2026 Puantaj Listesi - İstanbul DM, __EMPTY … __EMPTY_5"; "Zorunlu alan eşleştirilmedi: Sicil" | V31: s/g5.py, up/puantaj_title.xlsx |
| M32 | Reproduced | "Rapor İzleyicisi" and "Ayşe · Toplama" both see all 144 puantaj rows for all 6 people in 4 departments. The "(R)" control line was not re-run. | V32: s/g5.py |
| M33 | Reproduced | Planned 16 Ara and 22 Ara records (the second withdrawn): "2 açık uyarı" over 3 rows, including "DST-0039 … Puantaj verisi yok · Geri çekildi"; home "Kontrol bekleyen 2" | V33: s/h.py M33 |
| M34 | Reproduced | `<tr tabindex="0">`, role null, onclick is a function, 0 button/a inside; Enter and Space open 0 dialogs; a mouse click opens 1 | V34: s/e5.py M60 |
| M35 | Reproduced | Dashboard "30.8 sa", "27.8 sa", "4 system approval"; inbox "3:45 h · 1 people"; PDF "median 1 days" | V35: pages/en_Dashboard.txt, en_inbox.txt, dl/en_all_print.pdf |
| M36 | Reproduced | Sheet names "Giver → receiver (finalised rec" and "Entry delay (support day → day " | V36: dl/en_all.xlsx |
| M37 | Reproduced | At 390 px the "Vardiyalar" tab is cut at the edge (332–412); the personnel table is 515 px in a 352 px scroll box, so Durum shows only a green dot and Düzenle is hidden, with no scroll cue | V37: shots/m37_crop.png, s/f.py |
| M38 | Partly | The 819 px table sits in a `.table-scroll` box (overflow-x auto, 352 px) and can be swiped sideways. At first only "DESTEK / TARİH" and part of "BÖLÜMLER ARASI AKI…" are visible, Durum is off-screen and there is no scroll cue. | V38: shots/m38_390_list.png, s/f.py |
| M39 | Partly | With a 16 Ara planned record, Genel bakış shows "Onay bekleyen 5" and the default Dashboard shows 4 ("toplam 37 kayıt"), under the same label. The Dashboard **Bitiş can** be set to 2026-12-20 (onay 5, toplam 38). Only Başlangıç has `max=2026-12-15`, so future records can be included. | V39: s/h.py, s/i.py |
| M40 | Reproduced | Default 7 days: Özet "Destek veren kişi (kesinleşen) 4", Güne göre "2026-12-15 · 7 · Kesinleşen 0 … Destek veren kişi 6" | V40: pages/Raporlar.txt |
| M41 | Partly | Report text "Ortalama 1.9 gün, ortanca 1 gün" (dot decimal) vs Dönem özeti "1,9". The Dashboard says "ortalama 1,9 gün", not "2 gün". | V41: pages/rep4.txt, Dashboard.txt |
| M42 | Reproduced | Card "Birim raporu" → preview heading "Bölüm raporu", file "rapor-bolum-2026-12-09_2026-12-15.xlsx" | V42: pages/rep1.txt, s/i.py |
| M43 | Reproduced | Dashboard Excel "Destek matrisi" header ('Veren \\ Alan','Toplama','Sevkiyat','Mal Kabul','Stok Kontrol') has no total column; the screen shows TOPLAM | V43: dl/dash.xlsx |
| M44 | Reproduced | Gerçekleşen 2026-12-12 09:00–12:00 → "Destek kaydı karşı bölüm onayına gönderildi." under the footnote "Geçmiş tarihli giriş için açık dönem gerekir." | V44: s/e3.py |
| M45 | Reproduced | Mola -1: "kişi başı 1:01 saat"; Mola -30: "3:30 saat"; submit leaves the dialog open with 0 [role=alert]; only the native validationMessage "Value must be greater than or equal to 0." | V45: s/e3.py |
| M46 | Reproduced | Same department submission → console "Failed to load resource: the server responded with a status of 400 (Bad Request)" | V46: s/e1.py |
| M47 | Reproduced | Sidebar "Dashboard", page H1 "Dashboard", home card button "Dashboard ↗" in the Turkish UI | V47: pages/Dashboard.txt, shots/m75_home.png |
| M48 | Reproduced | The hint "Filtreleri değiştirebilir veya yeni bir kayıt ekleyebilirsin." appears under Dönem yönetimi, Parametreler, Uyumsuz destekler after review ("Açık uyumsuz destek yok.") and Okan's empty inbox | V48: pages/Dönem_yönetimi.txt, Parametreler.txt, s/e4.py |
| M49 | Partly | All 144 rows show "—" under ÇALIŞMA SÜRESİ. 138 of them have Giriş–Çıkış; the 6 "İşe gelmedi" rows have none, so not "each". | V49: s/g5.py (first run) |
| M50 | Reproduced | Workspace created 03:12 on 15 Ara: rows "2026-12-15 İşe geldi 07:30 – 18:30" for 5 people and "Mert Kaya 1002 2026-12-15 İşe gelmedi", which raises the DST-0003 mismatch | V50: pages/Veri_ve_kontroller.txt |
| M51 | Reproduced | Report "Farklı vardiya 0"; the page definition lists three types | V51: pages/rep2.txt, Uyumsuz_destekler.txt |
| M52 | Reproduced | Personel raporu "Mert Kaya 1002 Toplama 1 1 Mal Kabul 1"; the mismatch is on the pending planned DST-0003 | V52: pages/rep3.txt |
| M53 | Partly | List rows show only the receiving location ("Stok Kontrol → Toplama · İstanbul Dağıtım Merkezi"). The Bursa filter gives 6 rows, all labelled İstanbul. The **detail dialog does show both** ("Stok Kontrol · Bursa Operasyon Merkezi → Toplama · İstanbul…"). Stok Kontrol → Toplama is accepted with no warning. | V53: s/e5.py M76, s/a.py DST-0027 |
| M54 | Reproduced | After renaming "Toplama" to "Toplama Hattı" ("Tanım kaydedildi."), the record detail shows the new name, but the role option is still "Ayşe · Toplama · Bölüm yetkilisi" | V54: s/h.py |
| M55 | Reproduced | Admin inbox: every card has "Kimden işlem bekleniyor … Bölüm yetkilisi olarak senden" | V55: pages/Onay_kutusu.txt |
| M56 | Reproduced | Viewer home "4 kayıt onay bekliyor"; inbox "Bölümüne gelen destek kayıtlarını incele ve sonuçlandır.", "Bekleyen onaylar 0", "Sonuçlandırabileceğin bekleyen kayıt yok. Filtreleri değiştirebilir veya yeni bir kayıt ekleyebilirsin."; no "Yeni destek" button | V56: s/e4.py M6 |
| M57 | Reproduced | Dashboard "Onay bekleyen 4 kayıt · Planlanan (onaylı, gerçekleşmemiş) 2 kayıt" | V57: pages/Dashboard.txt |
| M58 | Partly | With an empty reason the dialog stays open and shows no in-app error. The textarea is `required`, so the browser shows its native bubble ("Please fill out this field."). | V58: s/e2.py M58 |
| M59 | Reproduced | Reason "a" → "Kayıt reddedildi; hesaplara dahil edilmeyecek."; history "Destek reddedildi · DST-0003 · a" | V59: s/e2.py M58 |
| M60 | Reproduced | After Escape, `document.activeElement` is BODY, both after a record row and after "Yeni destek" | V60: s/e5.py M60 |
| M61 | Reproduced | Dönem aç "Kullanıcı sınırı" lists "Rapor İzleyicisi"; the admin's closed-period error says "Adminin dönem açması gerekiyor." | V61: s/e3.py M61, s/e2.py M13 |
| M62 | Reproduced | Home "Dashboard" button is 91.6×18 px | V62: s/e5.py |
| M63 | Reproduced | (a) "6 satır · 3 destek kaydı oluşacak. Tek satırda hata varsa hiçbiri kaydedilmez." with rows 5–6 "Bu tarihte zaten kaydı var (DST-0001/DST-0003)". (b) A file with sicil 9999 gives "Satır 6: Sicil bulunamadı veya bu bölümde değil: 9999" and 0 rows; without that row, 5 rows load. | V63: s/g2.py, s/g3.py |
| M64 | Reproduced | "…için 2026-12-15 tarihinde…" | V64: s/e1.py |
| M65 | Reproduced | "R" is not mapped: "1 hata · Satır 3: Durum kodu eşleştirilmedi: "R"." while N/Yİ/G/HT/Üİ map. "Net Saat" is not mapped to Çalışma süresi (SÜRE "—"). | V65: s/g5.py, up/puantaj_codes.xlsx |
| M66 | Reproduced | Selin 13 Ara 15:30–23:30 (after the DST-0036 C shift that ends 13 Ara 08:00) → "Destek kaydı karşı bölüm onayına gönderildi."; no rest warning | V66: s/e3.py |
| M67 | Reproduced | List "15 Ara", puantaj/report "2026-12-15", "2026-12-09 – 2026-12-15 · Tüm bölümler", print header "Oluşturma: 15.12.2026 03:15:17" | V67: pages/*.txt, dl/list_print.pdf |
| M68 | Reproduced | Card "3:45 sa · 1 kişi", import preview "SÜRE (SA) 3,5" / "10", Dashboard "30,8 sa" | V68: pages/Onay_kutusu.txt, s/g3.py, Dashboard.txt |
| M69 | Partly | In a fresh workspace the sheet is **not empty** (header "Bölüm, Uyumsuz kayıt"; Toplama 1, Sevkiyat 1). After the only mismatched record is rejected, the sheet becomes empty (A1:A1, no headers) and the screen says "Uyumsuz destek (bölüm bazında) · Bu bölümde kayıt yok." | V69: dl/all30.xlsx vs dl/m30_all.xlsx, s/e4.py M30 |
| M70 | Reproduced | One click on "Yazdır / PDF" → print counter 2; "Tümünü yazdır" → 1 | V70: s/b.py |
| M71 | Reproduced | Bulk template rows 2026-12-15/1001/A and 1002 are both str; uploaded unchanged → "Bu tarihte zaten kaydı var (DST-0001)" and "(DST-0003)"; one "Veri" sheet, 0 data validations | V71: dl/bulk_tpl.xlsx, s/g2.py |
| M72 | Reproduced | "DST-0001 · önceki durum: approved · değişen: açıklama"; "Excel/CSV içe aktarıldı · attendance · 2 satır" | V72: s/h.py |
| M73 | Reproduced | aria-current null on all sidebar buttons; no skip link; Tab order logo → 5 sidebar items → Yönetim → English → Demodan çık → icon → role SELECT → "Toplu giriş" (11th) | V73: s/e5.py |
| M74 | Not reproduced | The sidebar is `position: fixed` (900 px) and stays in view while the page scrolls. The "ends at y≈900" look appears only in full-page screenshots. | V74: shots/m74_param_scrolled.png |
| M75 | Partly | "Geri bildirim ver" covers the home note "Onay, ret ve değişiklikler işlem geçmişinde sakla…" and, at 390 px, part of a list row ("Topla…"). On Parametreler, scrolled to the end, it covers footer text, not the switch. | V75: shots/m75_home.png, m38_390_list.png, m74_param_scrolled.png |
| M76 | Reproduced | "1006", "Bora Sahin", "Selin aydin" → "0 destek kaydı"; "bora şahin" → 6 | V76: s/e5.py |
| M77 | Reproduced | Start 2026-12-12, end 2026-12-10 → "0 destek kaydı", no message | V77: s/e5.py |
| M78 | Reproduced | Ayşe's card for 2-person DST-0038: "Puantaj verisi yok · Puantaj verisi yok", no names | V78: s/g5.py |
| M79 | Reproduced | Form "Destek alan bölüm" vs detail "DESTEK YAPILAN" | V79: s/explore2.py |
| M80 | Reproduced | Inbox "Onaya gönderildi: 07 Ara 03:12", "08 Ara 15:12" vs list "8 Ara · 07:00–15:30" | V80: pages/Onay_kutusu.txt, s/a.py |
| M81 | Reproduced | All 13 sheets: A1 not bold, column_dimensions empty, freeze_panes None, auto_filter None; no period row | V81: dl/all30.xlsx |
| M82 | Reproduced | Dönem aç with an empty reason → only native "Please fill out this field."; Parametreler 0 / -5 → no toast, validationMessage "Value must be greater than or equal to 1.", values 7/24/7 after reload | V82: s/e3.py M61 |
| M83 | Reproduced | The single form offers all 4 departments in both selects; Mal Kabul→Mal Kabul → "Destek veren ve alan bölüm farklı olmalı." only on submit; Toplu giriş with Toplama lists "Sevkiyat, Mal Kabul, Stok Kontrol" | V83: s/e1.py, s/g1.py |
| M84 | Reproduced | Rows "1 kişi | Planlanan 1 kişi" (PERSONEL and TÜR both repeat the head count) | V84: s/a.py listrows |
| M85 | Reproduced | Bölüm raporu (Son 30 gün) Reddedilen 3+1+4+0 = 8 vs Dönem özeti 4; Onay bekleyen 2+3+2+1 = 8 vs 4: each is double (the numbers differ from the claim's, the doubling is the same) | V85: pages/rep30_1.txt vs rep30_0.txt |

## Seen while verifying (not counted)
- DST-0005 is "Reddedildi" but its detail subtitle says "Karşı bölüm incelemesinde" (fresh workspace, s/a.py).
- DST-0013 is another "Sistem tarafından onaylandı" record with a person and a time before its deadline ("Karar: Ayşe · Toplama · 26 Kas 20:12", deadline 03 Ara), which supports M2.
- At 1350x900 with "Yönetim ve raporlar" expanded, the sidebar footer ("Sana özel demo alanı …") is cut at the bottom of the fixed sidebar (shots/m74_param_scrolled.png). Not re-checked from a fresh start.

85 candidates · 74 reproduced · 9 partly · 1 not reproduced · 1 not testable
