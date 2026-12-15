# Merged candidates · Destek Merkezi (before verification)

App: http://127.0.0.1:8732/ (demo mode). Inputs: `P/candidates_P.md` (pattern reviewer, 53 candidates) and `F/candidates_F.md` (free reviewer, 60 candidates), merged per `references/merge.md`.

Standard start ("fresh workspace" / "fresh page"): new browser context → open http://127.0.0.1:8732/ → click **Örnek verilerle dene** (role = Demo Yönetici). Role switch = the "Yetki akışını dene" select at the top. Records = sidebar "Destek kayıtları"; click a row's first cell to open the detail. "Yönetim ve raporlar" is a collapsible sidebar group (Dashboard, Veri ve kontroller, Raporlar, Tanımlar ve kullanıcılar, Dönem yönetimi, Parametreler, İşlem geçmişi). Desktop 1350x900 (P) / 1366x900 (F); phone 390x844.
Both reviewers worked on 15 Ara 2026 around 01:40–02:00 Turkish time (UTC+3). Seed dates are relative to workspace creation; some items (marked) only show when the workspace is created between 00:00 and 03:00 TR. Record numbers DST-0038 and up were created by the reviewers; the verifier's numbers may differ.

Evidence paths: "P:" = /tmp/claude-0/review/destek/P/, "F:" = /tmp/claude-0/review/destek/F/.

Groups: 85 · from both: 29 · P only: 25 · F only: 31. Two source candidates were split because they hold two separate defects: P C46 (→ M25, M26) and F C45 (→ M7, M8).

---

### M1 · Blocker · Decision-maker / Daily user / Field
Source: P C1, F C1
Claim: Automatic approval does not run on its own. In a fresh workspace DST-0007 stays "Onay bekliyor" with "Otomatik onay süresi doldu" (seen 25 min after creation) although Parametreler says "Otomatik onay süresi 7 takvim günü" and "Sunucu çalışırken kurallar her dakika kontrol edilir." It is approved only after an admin presses "Kuralları çalıştır". The reminder draft for DST-0004 ("1 gün kaldı") also appears only after the manual run.
Repro: fresh workspace · 1350 · 1) Wait at least 3 minutes. 2) Onay kutusu → read the DST-0007 card. 3) Open DST-0007 → "Son karar zamanı: 14 Ara 01:4x" (already past). 4) Parametreler → read the "Kural çalıştırma" text; note "Hazırlanmış bildirim taslağı yok." 5) "Kuralları çalıştır" → toast. 6) Onay kutusu again; İşlem geçmişi.
Look for: Before: "Onay bekliyor · Otomatik onay süresi doldu · 8 gündür · Onaya gönderildi: 07 Ara 01:40", "Bekleyen onaylar 4". After step 5: toast "Süresi dolan onaylar ve bildirim taslakları kontrol edildi.", DST-0007 gone from the inbox and "Onaylandı · Sistem onayı" in the list, İşlem geçmişi "Kurallar çalıştırıldı · 1 otomatik onay" / "Otomatik onay DST-0007", reminder draft for DST-0004 now present.
Evidence: P: pages/1350_02.txt, s/inbox.py output (state.json 4 pending incl. DST-0007; state2 after manual run 3). F: shots/p1_Onay k.png (before), s14 output.
Fix: Run the rule job on its schedule (or lazily at page load); otherwise remove the "her dakika" claim and show "son kural çalıştırma: <time>". Never show "süresi doldu" on a still-pending record without saying why.

### M2 · Major · Decision-maker / Auditor
Source: P C2
Claim: Seeded system approvals are attributed to a person and dated before their own deadline. DST-0028 detail: "Sistem tarafından onaylandı" + "Karar: Emre · Sevkiyat · 15 Ara 01:4x" + "Son karar zamanı: 20 Ara 09:30" (no automatic approval could have happened yet). The Excel "Kayıt listesi" puts a person in "Karar" for every "Sistem onayı" record. (Contrast: F saw the rule-run approval of DST-0007 exported with Karar = "Sistem", see M25.)
Repro: fresh workspace · 1350 · Destek kayıtları → open DST-0028 (row shows "Sistem onayı"). Then Raporlar → Başlangıç 2026-11-18 → "Destek kayıt listesi" → "Excel'e aktar".
Look for: detail lines "Sistem tarafından onaylandı" and "Karar: Emre · Sevkiyat"; Excel column "Karar": DST-0028 / DST-0026 → 'Emre · Sevkiyat', DST-0013 → 'Ayşe · Toplama', DST-0008 → 'Derya · Mal Kabul', although the list shows "Sistem onayı" for all four.
Evidence: P: s/detail.py output, dl/rep5_rapor-liste-2026-11-18_2026-12-15.xlsx.
Fix: For system approvals write "Karar: Sistem (otomatik onay)" with the real deadline time; export "Sistem" in the Karar column.

### M3 · Major · Decision-maker
Source: P C3
Claim: Three decided records have no decider, and the approval-time report leaves them out without saying so. Excel list: DST-0001 and DST-0002 ("Onaylandı") and DST-0005 ("Reddedildi") have an empty "Karar". "Onay süresi" counts 10+4+12 = 26 decisions, but the data holds 25 approved + 4 rejected = 29.
Repro: fresh workspace · Raporlar → Başlangıç 2026-11-18 → "Destek kayıt listesi" Excel; then "Giriş gecikmesi ve onay süresi" preview.
Look for: Excel rows DST-0001/0002/0005 "Karar" empty; preview "Karar verilen" Toplama 10, Sevkiyat 4, Mal Kabul 12 (sum 26). Approved 25 (Dönem özeti: Kesinleşen 23 + Planlanan 2) + Reddedilen 4 = 29 ≠ 26. Missing: Toplama receives DST-0002, Sevkiyat receives DST-0001 and DST-0005.
Evidence: P: dl/rep5_*.xlsx, dl/rep4.txt.
Fix: Every approve/reject stores user and time; fill them in the seed data; footnote any exclusion ("planlanan kayıtlar hariç").

### M4 · Major · Auditor / Field
Source: P C4
Claim: Records were sent for approval before they were entered. DST-0007: "Giriş 15 Ara 01:4x" and "Onaya gönderildi: 07 Ara 01:4x"; DST-0004: "Onaya gönderildi: 08 Ara 13:40" while Excel "Girildi" is 2026-12-14.
Repro: fresh workspace · Destek kayıtları → open DST-0007; compare "Giriş" and "Onaya gönderildi". Onay kutusu shows "Ne zamandır bekliyor 8 gündür".
Look for: Giriş date later than Onaya gönderildi in the same detail dialog.
Evidence: P: s/detail.py output (DST-0007), dl/rep5_*.xlsx.
Fix: Seed data and model keep sent_at ≥ created_at.

### M5 · Major · Decision-maker / Manager (export)
Source: P C5, F C14
Claim: The Excel "Girildi" column uses the UTC date, not the Turkish date on screen, so a record entered between 00:00 and 03:00 TR is dated the previous day; this also skews the "Giriş gecikmesi" metrics. Seen in the single-report export and in the EN combined export.
Repro: fresh workspace created between 00:00 and 03:00 TR (seed records get "now" as entry time) · open DST-0003 detail (or create any support, e.g. DST-0038/0039, and open it) → "Giriş 15 Ara 01:4x"; Raporlar → "Destek kayıt listesi" → Excel'e aktar → same record's "Girildi".
Look for: Detail "Giriş 15 Ara 01:44/01:45" vs Excel "Girildi 2026-12-14". Only visible for records created 00:00–03:00 TR; otherwise compare with a record created in that window.
Evidence: P: dl/rep5_*.xlsx row DST-0003. F: s15 output (detail) vs dl/rapor-liste-*.xlsx and dl/EN_destek-raporlari-*.xlsx row DST-0039.
Fix: Compute every calendar date in Europe/Istanbul, in delay statistics and in exports.

### M6 · Major · Daily user (department manager)
Source: P C6, F C33
Claim: The home "Onay bekleyen" card and the "Bugün kontrol etmen gerekenler" item count records waiting for the other department, so they do not match the user's own inbox. Ayşe: home 2 vs badge/inbox 1. Emre: home 4 (P saw 3) vs badge "Onay kutusu 3" / inbox (P saw 2); the extra is DST-0004 Sevkiyat → Mal Kabul. Okan: "1 kayıt onay bekliyor" while his inbox says "Sonuçlandırabileceğin bekleyen kayıt yok."
Repro: fresh workspace · role "Ayşe · Toplama" → Genel bakış; then Onay kutusu. Repeat with "Emre · Sevkiyat" (click the "N kayıt onay bekliyor" priority item) and Okan.
Look for: Genel bakış "Onay bekleyen N kayıt" / "N kayıt onay bekliyor" vs sidebar badge and "Bekleyen onaylar M" with N > M; Okan's empty inbox text.
Evidence: P: s/c6.py output. F: s12 output, shots/11_emre_home.png.
Fix: Split into "Senden onay bekleyen" and "Karşı bölümde bekleyen"; the to-do item counts only the first and links to the right list.

### M7 · Major · English user / First-time visitor
Source: P C15, F C45 (hierarchy words and title part)
Claim: The English UI mixes Turkish hierarchy words with English plurals, and the document title stays Turkish. Screen: "All bölüms", "All müdürlüks (2)", "All bölüms · All shifts", "Bölüm level support", "Bölüm level entry delay", "Calendar · day and bölüm", "rows give, columns receive bölüm", "Supporting bölüm" (New support form), header "BÖLÜM", Definitions card "Bölüms". Exports/PDF: "Giver bölüm", "Receiver müdürlük", "Giver müdürlük", "Linked bölüm", sheets "Bölüms" and "Mismatched - bölüm". `<title>` stays "Destek Merkezi · Bölümler arası işgücü desteği takibi" while `lang=en`.
Repro: fresh workspace · English → Dashboard, Reports, Definitions and users, New support (submit an empty interval); Reports → Print all / Export all to Excel; check `document.title`.
Look for: the strings above on screen and in the PDF/Excel.
Evidence: P: pages/en1350_04.txt, en1350_06.txt, en1350_07.txt, dl/print_all_en.pdf.txt, dl/en_all_*.xlsx. F: s36/s37 output, dl/EN_destek-raporlari-2026-12-09_2026-12-15.xlsx.
Fix: Translate level names (Department, Management unit, Directorate) or treat them as data and never add "s"; switch the title with the language.

### M8 · Minor · English user
Source: P C17, F C45 (audit message part)
Claim: The English Activity log shows Turkish entries: "Örnek çalışma alanı hazırlandı", "Tüm kayıtlar sentetiktir.", "Kayıt güncellendi; yeniden onaya gönderildi", "Destek onaya gönderildi".
Repro: fresh workspace · English → Activity log (after editing a record and submitting a new support for the last two).
Look for: those Turkish lines.
Evidence: P: pages/en1350_10.txt. F: s36/s37 output.
Fix: Store an event code and translate at render time.

### M9 · Major · English user / Decision-maker
Source: P C14
Claim: The Dashboard Excel export is entirely Turkish when the UI is English: sheet names "Özet", "Dönemler", "Bölümler", "Destek matrisi"; headers "Başlangıç", "Bitiş", "Bölüms", "Gruplama düzeyi", "Toplam kayıt", "Kesinleşen", "Ret oranı".
Repro: fresh workspace · English → Dashboard → "Export to Excel" → open the file.
Look for: the sheet names and first-row headers above.
Evidence: P: dl/en_dash_destek-dashboard-2026-11-18_2026-12-15.xlsx.
Fix: Build the dashboard export from the same i18n keys as the reports export.

### M10 · Major · Decision-maker / Field
Source: P C7, F C7
Claim: Very long supports with no break are accepted with no warning and approved with one click. 30 h with Mola 0 (P) and 13 h with Mola 0 (F) both go through; nothing checks the 11-hour daily limit (İş Kanunu md. 63). The list shows the 30 h record as "16 Ara · 06:00–12:00 (+1 gün)", which reads like 6 hours.
Repro: fresh workspace · admin · Yeni destek → (a) Başlangıç 2026-12-16 06:00, Bitiş 2026-12-17 12:00, Mola 0, Ece Yılmaz → Onaya gönder; role Emre → open the new record → Onayla. (b) Stok Kontrol → Toplama, 2026-12-16 07:00–20:00, Mola 0, Deniz Arslan → Onaya gönder.
Look for: (a) summary "1 kişi · kişi başı 30:00 saat"; toast "Destek kaydı karşı bölüm onayına gönderildi."; detail "Net süre (kişi başı) 30:00"; approval without confirmation; list "(+1 gün)". (b) summary "kişi başı 13:00 saat · Planlanan destek" with only "Puantaj verisi yok".
Evidence: P: s/chaos.py c1 run (DST-0038), s/act.py (Emre approve). F: shots/36_13h.png, s39 output.
Fix: Warn or block (configurable) when net daily work exceeds 11 h / a shift plus overtime limit, or require a reason; show the person's day total (puantaj plus support); show duration in the list ("30 sa").

### M11 · Major · Chaos user
Source: P C8
Claim: A support date in 2099 is accepted, and the list shows it without a year ("31 Ara · 09:00–12:00"), indistinguishable from 31 Dec 2026.
Repro: fresh workspace · Yeni destek → 2099-12-31 09:00–12:00, Mert Kaya → Onaya gönder → Destek kayıtları.
Look for: new row "31 Ara · 09:00–12:00 … Onay bekliyor"; Veri ve kontroller "2099-12-31 … Puantaj verisi yok".
Evidence: P: s/chaos.py c2 run (DST-0040), s/listq.py output.
Fix: Limit planned dates (e.g. ≤ 60 days ahead); show the year when it differs from the current year.

### M12 · Major · Field / Daily user
Source: P C9, F C4
Claim: Two non-overlapping supports for the same person on the same day are blocked as duplicates, so a morning loan blocks an afternoon loan, although the form offers "Vardiya dışı / kısmi (saatleri elle gir)". A real overlap gets a different message, so the date rule is a separate, stricter block.
Repro: fresh workspace · Yeni destek → Toplama → Mal Kabul (or Sevkiyat), 2026-12-15 13:00–15:00, Ece Yılmaz (already has DST-0001 08:00–12:00) → Onaya gönder.
Look for: dialog stays open with "Ece Yılmaz için 2026-12-15 tarihinde zaten destek kaydı var (DST-0001)."; overlapping times instead give "Personelin aynı saatlerde başka bir destek kaydı var."
Evidence: P: s/chaos.py c3 run. F: s11 output.
Fix: Block only overlapping intervals; allow several partial supports per day, at most warn when the day's total exceeds the shift/attendance time.

### M13 · Major · Auditor / Decision-maker
Source: P C10
Claim: Period protection applies to editing but not to withdrawal. Admin withdraws DST-0013 (23 Kas, approved, beyond the 7-day back-entry window, no open period) and "Kesinleşen" drops by one, while "Düzenle" on DST-0008 (18 Kas) in the same state is refused.
Repro: fresh workspace · admin · Destek kayıtları → note "Kesinleşen: 23 kayıt" → open DST-0013 → Geri çek → reason "test" → Geri çek. Then open DST-0008 → Düzenle → Onaya gönder.
Look for: toast "Destek geri çekildi.", "Kesinleşen: 22 kayıt"; DST-0008 edit refused with "Bu tarih için giriş kapalı … Adminin dönem açması gerekiyor."; Genel bakış still says "Geçmiş dönem korumalı".
Evidence: P: s/act.py DST-0013 run, s/edit.py DST-0008 run.
Fix: Apply the closed-period rule to withdrawals of approved records (or require an open period / second approval).

### M14 · Major · Daily user
Source: P C11
Claim: "Düzenle" on an approved record and "Onaya gönder" with no change sends it back to approval and removes it from Kesinleşen. (Related hypothesis from F: edits that only turn planned into actual should not reset approval.)
Repro: fresh workspace · admin · Destek kayıtları → note "Kesinleşen: 23" → open DST-0030 → Düzenle → Onaya gönder (no change).
Look for: toast "Destek kaydı karşı bölüm onayına gönderildi."; DST-0030 "Onay bekliyor"; "Kesinleşen: 22".
Evidence: P: s/edit.py output.
Fix: Detect no-change saves (disable the button until a field changes, or keep the approval).

### M15 · Major · Field / Auditor
Source: P C12
Claim: A receiving manager can approve a support for a person marked absent ("İşe gelmediği gün") with one click, no warning, no reason.
Repro: fresh workspace · role Emre → Destek kayıtları → open DST-0003 (Mert Kaya, "1 kontrol uyarısı") → Onayla.
Look for: buttons before "Uyumsuzluk nedeniyle iptal", "Reddet", "Onayla"; afterwards "Onaylandı · Elle sonuçlandırıldı" next to "Mert Kaya: İşe gelmediği gün destek kaydı".
Evidence: P: s/act.py u-sev run, s/edit.py detail output.
Fix: Require confirmation with a reason when approving a record with an open mismatch, or disable Onayla until it is reviewed.

### M16 · Major · Auditor
Source: P C13
Claim: After withdrawal the detail still shows the earlier approval and deadline ("Karar: Emre · Sevkiyat · 15 Ara 01:44", "Son karar zamanı: 20 Ara 09:30") next to "İptal edildi · Geri çekildi · Demo Yönetici". The giver-side admin can withdraw a record the receiver already approved.
Repro: fresh workspace · admin · open DST-0028 → Geri çek → reason → Geri çek → open DST-0028 again.
Look for: both "Geri çekildi · Demo Yönetici …" and "Karar: Emre · Sevkiyat" in the same dialog.
Evidence: P: s/act.py + s/detail.py output.
Fix: Show a history list (Onaylandı by X → Geri çekildi by Y); hide "Son karar zamanı" once decided.

### M17 · Major · Daily user
Source: P C19, F C46
Claim: The URL never changes between screens ("/" everywhere), so a screen or record cannot be bookmarked or shared, Back leaves the app, reload returns to Genel bakış, and switching language loses the place: on Raporlar with "Personel raporu" and Başlangıç 2026-11-20, "English" lands on Overview with report and dates gone; search text on Destek kayıtları is also lost after a language switch.
Repro: fresh workspace · visit Destek kayıtları, Onay kutusu, Raporlar, open a record (check `page.url`). Raporlar → Başlangıç 2026-11-20 → Personel raporu → English. Then F5.
Look for: `page.url` = "http://127.0.0.1:8732/" on every screen; heading "Workforce, in the right place." after the switch and after reload.
Evidence: P: s/d2.py output, evidence/probes/probes.json ("Destek kayıtları": typed_text_kept false). F: s5 output.
Fix: Routes or hash/query state (e.g. `/kayitlar`, `/onay`, `/kayit/DST-0037`, report and filters), restored after language switch and reload.

### M18 · Major · Decision-maker / Manager (PDF)
Source: P C20, F C21
Claim: The printed "Destek kayıt listesi" (Yazdır / PDF and Tümünü yazdır) cuts off the right-hand columns: the 20-column table is wider than the landscape page; "Tür" is clipped ("Du…", "Gerçekle…") and Durum, Sınıf, Girildi, Karar, Gerekçe / not are missing.
Repro: fresh workspace · Raporlar → Başlangıç 2026-11-18 → "Destek kayıt listesi" → "Yazdır / PDF" (or "Tümünü yazdır") → print preview / save as A4 PDF, last page.
Look for: rightmost visible column "Tür" then a cut "Du"; text lines ending in "7:30 G" / "Pla".
Evidence: P: dl/p7-7.png, dl/print_all_tr.pdf.txt. F: dl/print_snap1.pdf, shots/print1-1.png.
Fix: Print-specific column set (drop müdürlük/direktörlük), wrap, smaller font / scale to width, or split into two tables.

### M19 · Major · Phone user
Source: P C21
Claim: At 390 px on Raporlar the preview action row is wider than the card: "Tümünü Excel'e aktar" is cut at the right edge and "Tümünü yazdır" is off-screen with no scroll (page scrollWidth 390, row right edge ≈ 643 px).
Repro: fresh workspace · 390x844 · menu → Raporlar → scroll to "Önizleme".
Look for: "Excel'e aktar", "Yazdır / PDF", then a clipped icon button; "Tümünü yazdır" not visible.
Evidence: P: s/crop_rep.png, s/phone.py output (DIV.detail-buttons right 643).
Fix: flex-wrap the action row or stack it under the title on narrow screens.

### M20 · Major · Field (labour law)
Source: P C29, F C8
Claim: Breaks have no legal minimum. Seeded partial supports deduct a flat 15 min regardless of length: DST-0006 09:00–15:00 (6 h) → "15 dk mola", net 5:45, while İş Kanunu md. 68 requires at least 30 min for over 4 h up to 7.5 h. The manual form defaults Mola to 0 ("kişi başı 3:00 saat" for 09:00–12:00) and keeps 0 at 13 h (see M10).
Repro: fresh workspace · Destek kayıtları → open DST-0006 (or Onay kutusu card DST-0006); Raporlar → Destek kayıt listesi → Excel; Yeni destek → default "Mola (dakika) 0".
Look for: "Kayıt türü: Planlanan · 15 dk mola", "Net süre 5:45", card "5:45 sa · 1 kişi"; Excel "Mola (dk) 15", '5:45'; form "Mola (dakika) 0".
Evidence: P: dl/rep5_*.xlsx (DST-0006), s/form.py output. F: page_1.txt, dl/rapor-liste-*.xlsx row DST-0006.
Fix: Default break by duration (≤4 h 15, 4–7.5 h 30, >7.5 h 60 dk) and warn below the minimum; correct the seed data.

### M21 · Major · Daily user (HR)
Source: P C35, F C24
Claim: The attendance (puantaj) template contains sample rows dated today for real employee numbers (1001, 1003, 1002, 2026-12-15); uploading it unchanged overwrites real attendance (Selin Aydın's 15 Ara "07:30 – 18:30" becomes "— / 3,5 sa", Mert becomes "İzinli"). The sample working time "03;30" (semicolon typo) is read silently as 3,5 h. Template dates and times are text.
Repro: fresh workspace · Veri ve kontroller → Şablon indir → open it (sheet "Veri") → choose the same file in "Dosya seç" → "3 satırı kaydet".
Look for: template row ('1003','2026-12-15','Geldi',None,None,'03;30') (row 3, column "Çalışma süresi"); preview "0 hata", "SÜRE (SA) 3,5"; afterwards "Selin Aydın 1003 2026-12-15 İşe geldi — 3,5 sa" and mismatch line "İşe gelmediği gün destek kaydı (İzinli)".
Evidence: P: dl/tpl_puantaj-sablon.xlsx, s/imp2.py output. F: dl/puantaj-sablon.xlsx.
Fix: Obviously fake sample numbers (9999) or a separate "Örnek" sheet; "03:30"; reject "03;30"; show "N mevcut kayıt değişecek" before saving.

### M22 · Major · Decision-maker / Manager / Field
Source: P C52, F C11
Claim: No screen, report or export shows support in hours (adam-saat); every KPI, chart, matrix and report counts records or days, so a 2-hour and a 30-hour support weigh the same. Hours appear only per record ("Net süre") and in inbox cards ("Toplam saate etkisi").
Repro: fresh workspace · Dashboard and all six reports (Son 30 gün); Personel raporu, Birim raporu; Tümünü Excel'e aktar.
Look for: units "kayıt"/"kişi" only. Personel raporu columns "Personel · Sicil · Bağlı bölüm · Destek kaydı · Destek günü · Destek verdiği bölümler · Uyumsuz kayıt"; Bölüm raporu "Verilen, Alınan, Destek veren kişi, Onay bekleyen, Reddedilen, İptal"; Excel sheet "Personel" without hours.
Evidence: P: pages/1350_04.txt, dl/rep1.txt. F: rep_Person.txt, rep_Birim .txt, dl/destek-raporlari-*.xlsx.
Fix: Add net hours given/received to dashboard cards, matrix and Birim/Personel reports and exports.

### M23 · Major · Decision-maker / Manager (Excel)
Source: P C27, F C12, F C54
Claim: Exported dates, times, durations and percentages are text, and number formats are inconsistent: report Excel "Ret oranı" is text ('%13,8' / '%15,6'), "Uyumsuz destek" '1 / 1'; Dashboard Excel "Ret oranı" is a raw number 0.1379 / 0.1613 with format General; list export "Net süre (kişi başı)" '7:30', start "2026-12-13 07:00" and "Girildi" "2026-12-14" are str with General format, so they cannot be summed, sorted chronologically or filtered by date.
Repro: fresh workspace · Raporlar → Dönem özeti → Excel; Destek kayıt listesi → Excel; Dashboard → Excel'e aktar; inspect cell types (openpyxl).
Look for: cell types/values above (e.g. list B2, N2; Özet!B9 str; Dashboard Özet!L2 0.1613 General).
Evidence: P: dl/rep0_*.xlsx, dl/rep5_*.xlsx, dl/dash_*.xlsx. F: dl/rapor-liste-2026-11-16_2026-12-15.xlsx (s21/xl.py output), dl/rapor-ozet-*.xlsx, dl/destek-dashboard-2026-11-18_2026-12-15.xlsx.
Fix: Real datetimes (`dd.mm.yyyy hh:mm`), durations as numbers or `[h]:mm`, percentages as numbers with `%0,0` in all exports.

### M24 · Major · Daily user
Source: P C41, F C29
Claim: The records list is not in date order although the first column is "DESTEK / TARİH", and there is no sort control; records from different weeks are interleaved, and a newly created record for 2 Kas appears at the very top.
Repro: fresh workspace · Destek kayıtları, scroll (optionally create a record dated 2026-11-02).
Look for: "DST-0037 14 Ara, DST-0007 15 Ara, … DST-0001 15 Ara, DST-0035 12 Ara, DST-0030 8 Ara, DST-0028 7 Ara, DST-0036 12 Ara, … DST-0019 27 Kas, DST-0018 27 Kas, DST-0023 1 Ara, DST-0022 30 Kas, DST-0016 25 Kas, DST-0021 28 Kas".
Evidence: P: pages/1350_01.txt. F: page_0.txt, shots/32_mobile_list.png.
Fix: Sort by support start date, newest first (or state "giriş tarihine göre"); add sortable headers.

### M25 · Minor · Auditor / Manager
Source: P C46 (actor part), F C2
Claim: İşlem geçmişi credits the automatic approval to the person who pressed "Kuralları çalıştır" ("Otomatik onay · DST-0007 · Demo Yönetici · 15 Ara 01:47"), while the export's Karar column for DST-0007 says "Sistem".
Repro: fresh workspace · Parametreler → Kuralları çalıştır → İşlem geçmişi; Raporlar → Destek kayıt listesi → Excel'e aktar.
Look for: history "Otomatik onay / DST-0007 / Demo Yönetici · 15 Ara …"; export row DST-0007 Karar = "Sistem".
Evidence: P: s/inbox.py output. F: s15 output, dl/rapor-liste-2026-11-16_2026-12-15.xlsx.
Fix: Actor "Sistem (kural)" for rule runs; record the person who triggered the run in a separate field.

### M26 · Minor · Auditor / Manager
Source: P C46 (seed history part), F C37
Claim: The sample workspace's audit log has a single entry, so none of the 36 seeded approvals, rejections, cancellations and system approvals can be traced, although Genel bakış says "Onay, ret ve değişiklikler işlem geçmişinde saklanır."
Repro: fresh workspace · Yönetim ve raporlar → İşlem geçmişi.
Look for: "1 işlem · Örnek çalışma alanı hazırlandı", while Destek kayıtları shows "Reddedildi", "Geri çekildi" and "Sistem onayı".
Evidence: P: s/inbox.py output. F: page_8.txt.
Fix: Seed history events (sent, approved, rejected with reason) matching the seed records.

### M27 · Major · Domain expert
Source: F C3
Claim: A "Planlanan destek" can be submitted with a date in the past; once approved it stays "Planlanan" for good and never counts as kesinleşen.
Repro: 1366 · fresh page · Yeni destek → Toplama → Sevkiyat, 2026-12-12 09:00–12:00, Kayıt türü Planlanan, Ece Yılmaz → Onaya gönder; role "Emre · Sevkiyat" → Onay kutusu → Onayla on the new record.
Look for: toast "Destek kaydı karşı bölüm onayına gönderildi."; row "DST-0038 · 12 Ara · 09:00–12:00 · Planlanan · Onaylandı"; Kesinleşen card stays 23; export Sınıf = "Planlanan".
Evidence: F: s10/s13 output, dl/rapor-liste-*.xlsx row DST-0038.
Fix: Reject "Planlanan" when the end time is past (mirror of "Bitişi henüz gelmemiş destek 'gerçekleşen' olarak girilemez"); for approved planned records whose time has passed, prompt "Gerçekleşti mi?".

### M28 · Major · Domain expert / Daily user
Source: F C10
Claim: A mismatch on one person in a multi-person record can only be resolved by cancelling the whole record, which also removes the colleague whose attendance is fine.
Repro: 1366 · fresh page · create Mal Kabul → Toplama, Vardiya A, 2026-12-13, Gerçekleşen, Can Demir + Bora Şahin; Veri ve kontroller → upload puantaj 1004/13.12.2026/N/07:00/15:30 and 1006/13.12.2026/Üİ; Uyumsuz destekler → the record → İptal et.
Look for: "Bora Şahin: İşe gelmediği gün destek kaydı (Üİ) · Gerçekleşen 2 kişi"; cancel dialog "Uyumsuz desteği iptal et … hiçbir hesaba girmez" with no per-person option.
Evidence: F: shots/27_iptal.png, s29 output.
Fix: Per-person line status (remove/cancel one person) or split the record automatically.

### M29 · Major · Domain expert (puantaj reconciliation)
Source: F C13
Claim: The record-list export has one row per record, several people joined by commas in one cell and no sicil, so it cannot be matched against a puantaj by sicil and date.
Repro: fresh page · Raporlar → Destek kayıt listesi → Excel'e aktar → open.
Look for: row with Personel "Can Demir, Bora Şahin", Kişi 2; no Sicil column among the 20 headers.
Evidence: F: dl/rapor-liste-*.xlsx.
Fix: A per-person export: one row per person per record with Sicil, Ad, Tarih, Başlangıç, Bitiş, Net saat, Veren/Alan bölüm, Durum.

### M30 · Major · Manager
Source: F C18
Claim: The mismatch report contradicts itself and the period summary after a mismatched record is rejected: the by-type table shows 0 "İşe gelmediği gün" but lists such a record as "Açık", and Dönem özeti says 0 / 0.
Repro: fresh page · role Emre → Onay kutusu → Reddet DST-0003 with a reason → back to Demo Yönetici → Raporlar → Son 30 gün → Uyumsuz destek raporu, then Dönem özeti; Uyumsuz destekler page.
Look for: "Türe göre: İşe gelmediği gün 0 …" with row "DST-0003 … Mert Kaya: İşe gelmediği gün destek kaydı · Açık · Reddedildi"; Dönem özeti "Uyumsuz destek (açık / toplam) 0 / 0"; Uyumsuz destekler "Açık 0".
Evidence: F: rep_Uyumsu.txt, rep_Dönem .txt.
Fix: One inclusion rule for rejected records across type table, list and summary; show a rejected record's mismatch as closed.

### M31 · Major · Daily user / Domain expert (puantaj import)
Source: F C23
Claim: A puantaj file with a title row above the headers cannot be mapped: column dropdowns offer "__EMPTY", "__EMPTY_1"…, the title row counts as data, and there is no header-row choice.
Repro: fresh page · Veri ve kontroller → Dosya seç → .xlsx with row 1 "Aralık 2026 Puantaj Listesi - İstanbul DM" and row 2 headers (Sicil No, Ad Soyad, Tarih, Puantaj Kodu, Giriş, Çıkış, Net Saat), 9 data rows.
Look for: "10 satır okundu"; selects list "Aralık 2026 Puantaj Listesi - İstanbul DM | __EMPTY | __EMPTY_1 … __EMPTY_5"; "Zorunlu alan eşleştirilmedi: Sicil".
Evidence: F: shots/24_puantaj_map.png, s26 output, puantaj_tr.xlsx.
Fix: Detect the header row (first row with ≥3 non-empty text cells), offer a "Başlık satırı" selector; never show library placeholder names.

### M32 · Major · Domain expert (KVKK)
Source: F C28
Claim: Department managers and the report viewer see the full daily attendance of every employee in every department, including absence codes such as "(R)" (sick report), which is health-related personal data.
Repro: fresh page · upload a puantaj with Mert Kaya 16.12.2026 "R" (see M65) → role "Rapor İzleyicisi" → Yönetim ve raporlar → Veri ve kontroller; repeat as "Ayşe · Toplama".
Look for: both roles see "Yüklü puantaj verileri" with 143 "İşe geldi" rows across all 6 people and 4 departments; control list "Mert Kaya … İşe gelmediği gün destek kaydı (R)".
Evidence: F: s40 output ("puantaj rows shown: 143" for both roles).
Fix: Limit puantaj rows to the user's department staff and support dates; show non-HR roles only "İşte değil".

### M33 · Major · Daily user
Source: P C38, F C30
Claim: Planned supports for future days raise "Puantaj verisi yok" warnings, inflating "Kontrol bekleyen" and the review list; the control list also shows a withdrawn record, and its header count does not match the rows.
Repro: fresh workspace · create planned records for future days (P: 2026-12-16 and 2026-12-22, then withdraw the second; F: Toplu giriş → Toplama → Mal Kabul → Excel'den doldur with rows for 16, 17, 19, 21 Dec → Onaya gönder) → Veri ve kontroller → Puantaj kontrol listesi; Genel bakış.
Look for: P: "3 açık uyarı" over 4 rows, one "Geri çekildi". F: "7 açık uyarı" incl. "Ece Yılmaz 2026-12-21 DST-0044 … Puantaj verisi yok · İnceleme bekliyor"; home "Kontrol bekleyen 3 uyarı" / EN "3 timesheet warnings".
Evidence: P: s/imp2.py output. F: s26 output.
Fix: No missing-attendance warning before the support day has ended (re-check after that day's puantaj loads); drop withdrawn/cancelled records from the list.

### M34 · Major · Accessibility user
Source: F C39
Claim: In Destek kayıtları rows are focusable (tabindex=0) and open the detail on click, but Enter and Space do nothing and the row has no button or link, so keyboard users cannot open a record.
Repro: fresh page · Destek kayıtları → Tab to (or focus) the first row → Enter, then Space.
Look for: `tr tabindex=0`, `role=null`, onclick set, 0 `button/a` inside; `[role=dialog]` count 0 after Enter/Space.
Evidence: F: s33/s34 output.
Fix: Real `<button>`/`<a>` on the record ID and Enter/Space on the row, or drop the row tabindex.

### M35 · Minor · English user
Source: P C16
Claim: English screens keep Turkish units and broken plurals: "30.6 sa", "27.8 sa" (Dashboard approval time), "4 system approval", "3:45 h · 1 people" (Approval inbox), PDF "median 1 days".
Repro: fresh workspace · English → Dashboard (Approval time box); Approval inbox; Reports → Print all.
Look for: the quoted strings.
Evidence: P: pages/en1350_04.txt, en1350_02.txt, dl/print_all_en.pdf.txt line 91.
Fix: "30.6 h", "4 system approvals", "1 person", "median 1 day".

### M36 · Minor · English user (export)
Source: P C18
Claim: English "Export all to Excel" has sheet names cut at 31 characters: "Giver → receiver (finalised rec", "Entry delay (support day → day ".
Repro: fresh workspace · English → Reports → Export all to Excel → open.
Look for: those sheet names.
Evidence: P: dl/en_all_destek-raporlari-2026-12-09_2026-12-15.xlsx.
Fix: Short sheet names ("Giver-receiver", "Entry delay").

### M37 · Minor · Phone user
Source: P C22
Claim: At 390 px, Tanımlar ve kullanıcılar tabs are cut ("Vardiya…") and the personnel table's Durum and Düzenle columns are outside the card (table 515 px in 352 px) with no scroll cue.
Repro: fresh workspace · 390x844 · Tanımlar ve kullanıcılar.
Look for: cut tab "Vardiya"; status pill only a green dot at the edge.
Evidence: P: s/crop_tan.png.
Fix: Scroll shadow on tabs/tables or a card layout on phones.

### M38 · Minor · Daily user (mobile)
Source: F C47
Claim: At phone width the records table is 827 px wide inside a 390 px viewport, so the Durum column is off-screen. (P's test log says list tables scroll inside cards at 390; verify whether a scroll cue exists.)
Repro: 390x844 · fresh page · menu → Destek kayıtları.
Look for: TABLE right edge 827 px; only "DESTEK / TARİH" and part of "BÖLÜMLER ARASI AKI…" visible; no status.
Evidence: F: shots/32_mobile_list.png, s34 output.
Fix: Stacked cards under ~640 px with ID, date, flow and status on the first line.

### M39 · Minor · Decision-maker / Manager
Source: P C23, F C60
Claim: "Onay bekleyen" differs between Genel bakış and Dashboard with the same label: the home card is all-time, the Dashboard uses the selected period, and Dashboard/Reports "Bitiş" cannot go past today (input max = today), so planned future supports never appear there.
Repro: fresh workspace · Yeni destek → 2026-12-16 09:00–12:00, Ece → Onaya gönder (F: the bulk future records of M33); compare Genel bakış and Dashboard "Onay bekleyen"; try Dashboard Bitiş 2026-12-20.
Look for: P: Genel bakış 4 vs Dashboard 3; Bitiş `max="2026-12-15"`; Dashboard "toplam 38 kayıt" vs 41 records. F: Genel bakış (EN) "Awaiting approval 10 records" vs Dashboard "Onay bekleyen 4 kayıt"; no period on the home card.
Evidence: P: s/vals.py output, s/prop.py. F: s36 output, s38 output.
Fix: Put the scope in the label ("tümü" / "seçili dönemde" / "bugüne kadar") or allow future dates for planned records.

### M40 · Minor · Decision-maker / Manager
Source: P C24, F C20
Claim: "Destek veren kişi" means two things in Dönem özeti: the Özet row "Destek veren kişi (kesinleşen)" counts only final records, the "Güne göre" column with the same name counts pending/planned ones.
Repro: fresh workspace · Raporlar → Dönem özeti (default last 7 days; also Son 30 gün).
Look for: Özet "Destek veren kişi (kesinleşen) 4"; Güne göre "2026-12-15 · Toplam 7 · Kesinleşen 0 · … · Destek veren kişi 6"; with Son 30 gün "2026-12-13 … Kesinleşen 0 … Destek veren kişi 2".
Evidence: P: pages/1350_06.txt, dl/rep0_*.xlsx "Günlük". F: page_4.txt, rep_Dönem .txt.
Fix: Count only finalised records or rename "Destek veren kişi (tüm kayıtlar)".

### M41 · Minor · Designer / Manager (TR number format)
Source: P C25, F C16
Claim: The entry-delay note uses a dot decimal in the Turkish UI and PDF ("Ortalama 1.9 gün, ortanca 1 gün") while elsewhere commas are used (Dönem özeti "Ortalama giriş gecikmesi (gün) 1,9", "%13,8"); the Dashboard rounds the same value to "ortalama 2 gün".
Repro: fresh workspace · Raporlar (Son 30 gün) → "Giriş gecikmesi ve onay süresi"; Dönem özeti; Dashboard.
Look for: "Ortalama 1.9 gün"; "1,9"; "ortalama 2 gün".
Evidence: P: dl/rep4.txt, dl/print_all_tr.pdf.txt line 91. F: rep_Giriş .txt, rep_Dönem .txt, s38 output.
Fix: `Intl.NumberFormat('tr-TR',{maximumFractionDigits:1})` in all text.

### M42 · Minor · Designer
Source: P C26
Claim: The same report has two names: card "Birim raporu" vs preview/PDF title "Bölüm raporu" (file "rapor-bolum-….xlsx").
Repro: fresh workspace · Raporlar → "Birim raporu".
Look for: preview heading "Bölüm raporu".
Evidence: P: dl/rep1.txt.
Fix: One name.

### M43 · Minor · Decision-maker (Excel)
Source: P C28
Claim: Dashboard Excel "Destek matrisi" has no TOPLAM column, which the screen matrix has.
Repro: Dashboard → Excel'e aktar.
Look for: header ('Veren \\ Alan', 'Toplama', 'Sevkiyat', 'Mal Kabul', 'Stok Kontrol') only.
Evidence: P: dl/dash_*.xlsx.
Fix: Add the total column.

### M44 · Minor · Daily user
Source: P C30
Claim: The form says "Geçmiş tarihli giriş için açık dönem gerekir", but a record 3 days back is saved without any open period (Parametreler: "Geriye dönük giriş 7 gün").
Repro: fresh workspace · Yeni destek → Gerçekleşen, 2026-12-12 09:00–12:00, Mert Kaya → Onaya gönder.
Look for: toast "Destek kaydı karşı bölüm onayına gönderildi." under that footnote.
Evidence: P: s/chaos.py c2 run (DST-0039).
Fix: "7 günden eski tarihler için açık dönem gerekir" (read from the parameter).

### M45 · Minor · Chaos user / Daily user
Source: P C31, F C6
Claim: A negative break makes the live summary show more net hours than the interval, and submission then fails with no app message (only a browser tooltip); the dialog stays open.
Repro: fresh workspace · Yeni destek → 2026-12-16 09:00–10:00 with Mola -1 (P) or 09:00–12:00 with Mola -30 (F), Mert Kaya / Ece → read summary → Onaya gönder.
Look for: "1 kişi · kişi başı 1:01 saat" (P) / "kişi başı 3:30 saat" (F); no `[role=alert]` or app message.
Evidence: P: s/chaos.py c1 run. F: s10 output case `neg_mola`.
Fix: Clamp break ≥ 0 in the calculation and show an inline Turkish error under the field.

### M46 · Minor · Developer / Designer
Source: P C32
Claim: Every rejected form submission (same department, bad times, duplicate…) produces "HTTP 400 /api/state" and a console error.
Repro: fresh workspace · Yeni destek → Toplama for both departments, Ece → Onaya gönder; watch the console.
Look for: "Failed to load resource: the server responded with a status of 400 (Bad Request)".
Evidence: P: s/chaos.py c1 run errors.
Fix: Validate client-side first; treat 4xx validation as handled.

### M47 · Minor · Designer / Turkish user
Source: P C33, F C44
Claim: The Turkish UI uses the English word "Dashboard" as sidebar item, page title (H1) and home link/button ("Dashboard ↗" on the "Bölümler arası destek dağılımı" card), next to "Genel bakış".
Repro: fresh workspace · sidebar "Yönetim ve raporlar" → "Dashboard"; home chart card footer.
Look for: "Dashboard" in a lang="tr" page (sidebar, H1, link).
Evidence: P: pages/1350_04.txt. F: shots/02_home.png, s38 output.
Fix: "Gösterge paneli" / "Pano" / "Analiz".

### M48 · Minor · Designer
Source: P C34, F C35
Claim: The generic empty-state hint "Filtreleri değiştirebilir veya yeni bir kayıt ekleyebilirsin." appears on screens with no filters and no add action: Dönem yönetimi ("Açılmış geçmiş dönem bulunmuyor."), Parametreler ("Hazırlanmış bildirim taslağı yok."), Uyumsuz destekler after the only mismatch is resolved ("Açık uyumsuz destek yok."), Okan's Onay kutusu.
Repro: fresh workspace · Dönem yönetimi; Parametreler (before running rules); Uyumsuz destekler after resolving the mismatch.
Look for: the hint under each empty state.
Evidence: P: pages/1350_08.txt, 1350_09.txt. F: page_6.txt, page_7.txt, s14 output, shots/p7_Parame.png.
Fix: Page-specific copy ("Geçmiş tarihli giriş gerekiyorsa 'Dönem aç' ile pencere aç.").

### M49 · Minor · Field / Daily user
Source: P C36, F C32
Claim: "ÇALIŞMA SÜRESİ" is "—" for all 144 seeded attendance rows although each has Giriş–Çıkış, so the mismatch rule "günlük destek toplamının çalışma süresini aşması" has no data in the demo ("Çalışma süresini aşan 0").
Repro: fresh workspace · Veri ve kontroller → Yüklü puantaj verileri.
Look for: "İşe geldi · 07:30 – 18:30 · —" in every row.
Evidence: P: pages/1350_05.txt. F: page_3.txt.
Fix: Derive the duration from Giriş–Çıkış when no duration was imported (labelled gross/net), or seed it.

### M50 · Minor · Field (sample data realism)
Source: P C37, F C31
Claim: At ~01:40 on 15 Ara the sample attendance already holds the whole day (check-outs 18:30) and marks Mert Kaya "İşe gelmedi" for a day that has not started, which raises a mismatch on DST-0003 (planned 13:00–17:00).
Repro: fresh workspace shortly after midnight TR · Veri ve kontroller → Yüklü puantaj verileri.
Look for: "Ece Yılmaz 1001 · 2026-12-15 · İşe geldi · 07:30 – 18:30" (and 5 others); "Mert Kaya 1002 · 2026-12-15 · İşe gelmedi".
Evidence: P: pages/1350_05.txt. F: page_3.txt.
Fix: Seed attendance only up to yesterday/now, or label today's rows "plan" / use a planned absence.

### M51 · Minor · Designer
Source: P C39
Claim: The mismatch report lists a type "Farklı vardiya" that the Uyumsuz destekler page definition (three types) does not mention.
Repro: fresh workspace · Uyumsuz destekler (definition) vs Raporlar → Uyumsuz destek raporu → "Türe göre".
Look for: "Farklı vardiya 0".
Evidence: P: pages/1350_03.txt, dl/rep2.txt.
Fix: Add it to the definition or remove it.

### M52 · Minor · Decision-maker
Source: P C40
Claim: "Personel bazında kesinleşen destek" gives Mert Kaya "Uyumsuz kayıt 1", but that mismatch (DST-0003) is on a pending planned record.
Repro: fresh workspace · Raporlar → Başlangıç 2026-11-18 → Personel raporu.
Look for: "Mert Kaya 1002 Toplama 1 1 Mal Kabul 1".
Evidence: P: dl/rep3.txt.
Fix: Count only finalised records' mismatches, or rename "Uyumsuz kayıt (tümü)".

### M53 · Minor · Daily user / Domain expert
Source: P C42, F C48
Claim: Cross-site supports show only the receiving side's location: Stok Kontrol (BUR, Bursa Operasyon Merkezi) lends staff to İstanbul for 2-hour slots and full shifts, yet rows show only "İstanbul Dağıtım Merkezi"; filtering by "Bursa Operasyon Merkezi" lists 6 rows each labelled İstanbul. The new form accepts "Stok Kontrol · BUR → Toplama · IST" with no warning.
Repro: fresh workspace · Tanımlar ve kullanıcılar → Bölümler; Destek kayıtları → DST-0027; Lokasyon = Bursa Operasyon Merkezi.
Look for: "Stok Kontrol · STK · Bursa Operasyon Merkezi"; "DST-0027 · 5 Ara · 13:00–15:00 · Stok Kontrol → Toplama · İstanbul Dağıtım Merkezi"; "6 destek kaydı" each "… / İstanbul Dağıtım Merkezi".
Evidence: P: s/bursa.py output. F: s6 output, page_0.txt, s39.
Fix: Show both locations ("BUR → IST"); optionally warn on cross-site support (travel, per diem).

### M54 · Minor · Admin
Source: P C43
Claim: Renaming department "Toplama" to "Toplama Hattı" updates lists, inbox and Excel, but the role switcher still says "Ayşe · Toplama · Bölüm yetkilisi".
Repro: fresh workspace · Tanımlar ve kullanıcılar → Bölümler → Toplama → Düzenle → "Toplama Hattı" → Kaydet → open the role select.
Look for: option "Ayşe · Toplama · Bölüm yetkilisi".
Evidence: P: s/rename.py output.
Fix: Build the user label from the current department name.

### M55 · Minor · Admin
Source: P C44
Claim: The admin's inbox cards say "Kimden işlem bekleniyor … Bölüm yetkilisi olarak senden" although the admin is "Sistem yöneticisi".
Repro: fresh workspace · admin · Onay kutusu.
Look for: "Bölüm yetkilisi olarak senden" on every card.
Evidence: P: pages/1350_02.txt.
Fix: "Sistem yöneticisi olarak sen de sonuçlandırabilirsin".

### M56 · Minor · Viewer / First-time visitor
Source: P C45, F C34
Claim: The read-only "Rapor İzleyicisi" gets action-oriented approval UI: home "Öncelikli işler … 3 kayıt onay bekliyor" (P saw "Onay bekleyen 4"), and an Onay kutusu with "Bekleyen onaylar 0", "Bölümüne gelen destek kayıtlarını incele ve sonuçlandır." and the empty state "Sonuçlandırabileceğin bekleyen kayıt yok. Filtreleri değiştirebilir veya yeni bir kayıt ekleyebilirsin." although this role has no "Yeni destek".
Repro: fresh workspace · role "Rapor İzleyicisi" → Genel bakış → Onay kutusu.
Look for: the strings above.
Evidence: P: s/viewer.py output. F: s17 output, shots/18_viewer_home.png.
Fix: Hide Onay kutusu and the action list for viewers, or show a read-only list ("3 kayıt karşı bölüm onayında").

### M57 · Minor · Decision-maker
Source: P C47
Claim: Dashboard card "Onay bekleyen 4 kayıt" carries the subtitle "Planlanan (onaylı, gerçekleşmemiş) 2 kayıt", a different status.
Repro: fresh workspace · Dashboard.
Look for: that subtitle under "Onay bekleyen".
Evidence: P: pages/1350_04.txt.
Fix: Own card or a clearly separate line.

### M58 · Minor · Chaos user
Source: P C48
Claim: In the reject dialog, "Gerekçeyle reddet" with an empty reason does nothing and shows no message.
Repro: fresh workspace · role Emre → open DST-0003 → Reddet → leave reason empty → Gerekçeyle reddet.
Look for: dialog stays open, no error text.
Evidence: P: s/act.py u-sev run.
Fix: "Ret gerekçesi zorunlu." under the field.

### M59 · Minor · Daily user
Source: F C38
Claim: A rejection is accepted with a one-character reason.
Repro: fresh page · role Emre · Sevkiyat → Onay kutusu → DST-0003 → Reddet → type "a" → Gerekçeyle reddet.
Look for: toast "Kayıt reddedildi; hesaplara dahil edilmeyecek."; history "Destek reddedildi · DST-0003 · a".
Evidence: F: s13 output.
Fix: Minimum length (e.g. 10 characters) or reason category plus note.

### M60 · Minor · Accessibility
Source: P C49, F C40
Claim: After a dialog is closed with Escape, focus goes to `<body>` instead of the element that opened it (record row or "Yeni destek").
Repro: fresh workspace · Destek kayıtları → open any record (or focus "Yeni destek" → Enter) → Escape → check `document.activeElement`.
Look for: activeElement = BODY.
Evidence: P: s/detail.py output ("focus: <body>"). F: s33 output "after Esc dialog count 0 focus BODY".
Fix: Store the opener and focus it on close.

### M61 · Minor · Admin
Source: P C50
Claim: "Dönem aç" offers "Rapor İzleyicisi" under "Kullanıcı sınırı", a role that cannot enter records; the closed-period error tells the admin "Adminin dönem açması gerekiyor."
Repro: fresh workspace · Dönem yönetimi → Dönem aç; admin → DST-0008 → Düzenle → Onaya gönder.
Look for: option "Rapor İzleyicisi"; the message text.
Evidence: P: s/edit.py output.
Fix: List only users who can enter; for admins "Önce Dönem yönetiminden bu tarihi aç."

### M62 · Minor · Accessibility
Source: P C51
Claim: The "Dashboard" button on the home card is 92×18 px (below the 24 px target).
Repro: fresh workspace · Genel bakış; measure the button.
Look for: height 18 px.
Evidence: P: evidence2/evidence.json small_targets.
Fix: min-height 24–44 px.

### M63 · Minor · Daily user (bulk entry)
Source: P C53, F C26
Claim: Bulk entry hides how rows become records and lets one bad row block everything. With 2 people × 3 days it says "6 satır · 3 destek kaydı oluşacak" without explaining that same-day people are merged; rows with errors block all ("Tek satırda hata varsa hiçbiri kaydedilmez"). "Excel'den doldur" with one bad row loads none of the valid rows.
Repro: fresh workspace · (a) Toplu giriş → tick Ece and Mert → Vardiya A → Satırları oluştur. (b) Toplu giriş → Destek alan Mal Kabul → Excel'den doldur with 6 rows, one sicil 9999 (then the same file without it).
Look for: (a) "6 satır · 3 destek kaydı oluşacak"; rows 5–6 "Bu tarihte zaten kaydı var (DST-0001/0003)". (b) "Satır 5: Sicil bulunamadı veya bu bölümde değil: 9999", then "Henüz satır yok. … 0 satır"; without that row 5 rows load.
Evidence: P: s/bulk2.py output. F: s20 output, upload_bulk_tr.xlsx vs upload_bulk_tr2.xlsx.
Fix: "6 satır → 3 kayıt (aynı gündeki kişiler tek kayıtta)"; load valid rows and mark invalid ones in the grid; offer "hatalı satırları atla".

### M64 · Minor · Daily user (TR format)
Source: F C5
Claim: Validation messages show ISO dates inside Turkish text.
Repro: as M12.
Look for: "…için 2026-12-15 tarihinde…" instead of "15.12.2026".
Evidence: F: s10/s11 output.
Fix: Format dates in messages with `tr-TR` (dd.MM.yyyy).

### M65 · Minor · Domain expert (puantaj codes)
Source: F C27
Claim: On puantaj import the common code "R" (rapor) is not auto-mapped while Yİ, HT, Üİ, N and G are, and "Net Saat" is not auto-mapped to "Çalışma süresi".
Repro: fresh page · Veri ve kontroller → Dosya seç → file with codes N, R, Yİ, G, HT, Üİ and column "Net Saat".
Look for: "R => — seçin —", "Satır 3: Durum kodu eşleştirilmedi: "R".", "Çalışma süresi => — seçilmedi —".
Evidence: F: s27 output, shots/25_puantaj_map2.png, puantaj_tr2.xlsx.
Fix: Add R/RP, Mİ, ÜT/RT etc. to the default dictionary; match "Net saat", "Çalışılan saat", "Fiili süre" to Çalışma süresi.

### M66 · Minor · Domain expert (shift rest)
Source: F C9
Claim: Support starting 7.5 hours after the same person's night shift ended is accepted with no rest-period warning.
Repro: fresh page · Yeni destek → Sevkiyat → Toplama, 2026-12-13 15:30–23:30, Mola 30, Gerçekleşen, Selin Aydın (DST-0036 C shift ends 13 Ara 08:00) → Onaya gönder.
Look for: summary only "Selin Aydın: Puantaj verisi yok", then "Destek kaydı karşı bölüm onayına gönderildi."
Evidence: F: s39 output.
Fix: Warn when fewer than 11 consecutive rest hours separate the previous work/support block from the new one.

### M67 · Minor · Daily user (TR format)
Source: F C15
Claim: Dates appear in three formats: "15 Ara" in lists, ISO "2026-12-15" in puantaj tables, report subtitles and exports, and "15.12.2026" in the print header.
Repro: fresh page · Veri ve kontroller → Yüklü puantaj verileri; Raporlar (any); print a report.
Look for: "Ece Yılmaz 1001 · 2026-12-15", "2026-12-09 – 2026-12-15 · Tüm bölümler", "Oluşturma: 15.12.2026 01:52:17".
Evidence: F: page_3.txt, page_4.txt, dl/print_snap1.pdf.
Fix: dd.MM.yyyy (or "15 Ara 2026") wherever a person reads a date.

### M68 · Minor · Daily user
Source: F C17
Claim: Durations use three notations: "3:45 sa" (h:mm) on cards, "8,5" in the puantaj import preview "SÜRE (SA)", "30,6 sa" in approval-time statistics.
Repro: fresh page · Onay kutusu card; Veri ve kontroller → upload a puantaj with Net Saat "8,5" → "3. Kontrol"; Dashboard "Onay süresi".
Look for: "3:45 sa · 1 kişi", "SÜRE (SA) 8,5", "30,6 sa".
Evidence: F: page_1.txt, s28 output, s38 output.
Fix: One notation for work time everywhere, exports included.

### M69 · Minor · Manager (Excel)
Source: F C19
Claim: The "Uyumsuz - bölüm" sheet of the combined export is completely empty (no headers), and the on-screen block says "Bu bölümde kayıt yok." when all departments are selected.
Repro: fresh page · Raporlar → Son 30 gün → Tümünü Excel'e aktar → sheet "Uyumsuz - bölüm"; on screen Birim raporu.
Look for: dimension "A1:A1", rows []; "Uyumsuz destek (bölüm bazında) · Bu bölümde kayıt yok."
Evidence: F: dl/destek-raporlari-2026-11-16_2026-12-15.xlsx.
Fix: Always write the header row (Bölüm, Açık, İncelendi, İptal); empty text "Seçili dönemde uyumsuz kayıt yok."

### M70 · Minor · Manager
Source: F C22
Claim: One click on "Yazdır / PDF" calls `window.print()` twice ("Tümünü yazdır" once).
Repro: fresh page · Raporlar → Destek kayıt listesi → override `window.print` with a counter → click "Yazdır / PDF".
Look for: counter 2 after one click (3 after "Tümünü yazdır").
Evidence: F: s22/s23 output.
Fix: Remove the duplicate print trigger.

### M71 · Minor · Daily user
Source: F C25
Claim: The bulk-entry template's sample rows cannot be imported into the sample workspace (they collide with existing data); dates are text, no Vardiya validation list, no instructions sheet.
Repro: fresh page · Toplu giriş → Şablon → open → upload unchanged with Toplama → Sevkiyat.
Look for: row 2 "2026-12-15 · 1001 · A" → "Bu tarihte zaten kaydı var"; row 3 "1002" (Mert Kaya, "İşe gelmedi" on 2026-12-15); no data validation.
Evidence: F: dl/toplu-destek-sablon.xlsx.
Fix: Future date and conflict-free people in the sample, an "Açıklama" sheet, a Vardiya list validation, real dates.

### M72 · Minor · Manager
Source: F C36
Claim: The audit log shows internal English identifiers inside Turkish entries.
Repro: fresh page · edit an approved record (DST-0001 → Düzenle → change Açıklama → Onaya gönder); import any puantaj; İşlem geçmişi.
Look for: "… önceki durum: approved · değişen: kayıt türü, açıklama" and "Excel/CSV içe aktarıldı · attendance · 9 satır".
Evidence: F: s33 output.
Fix: Map status and entity codes to labels ("Onaylandı", "Puantaj").

### M73 · Minor · Accessibility user
Source: F C41
Claim: The sidebar does not mark the current page (`aria-current` null everywhere) and there is no skip link; main content is reached after 11 Tab stops.
Repro: fresh page · inspect aside buttons; press Tab repeatedly.
Look for: `aria-current=null` on active "Genel bakış"; Tab order logo → Genel bakış → … → SELECT role → Toplu giriş.
Evidence: F: s4/s7 output.
Fix: `aria-current="page"` and an "İçeriğe geç" skip link.

### M74 · Minor · UI designer
Source: F C42
Claim: On pages taller than the viewport the white sidebar background stops at the first screen height; the sidebar footer straddles the edge.
Repro: fresh page · Parametreler (or Genel bakış) → full-page screenshot.
Look for: white panel ends at y≈900; "Sana özel demo alanı / Son kullanımdan 3 gün sonra silinir" half on white, half on grey.
Evidence: F: shots/p7_Parame.png, shots/02_home.png, shots/p5_Tanıml.png.
Fix: `position: sticky; height: 100vh` or full-height sidebar.

### M75 · Minor · UI designer
Source: F C43
Claim: The floating "Geri bildirim ver" button covers content: the "Her destek izlenebilir" note, Parametreler toggles, and the right edge of mobile list rows.
Repro: fresh page · Genel bakış, Parametreler; 390x844 Destek kayıtları.
Look for: overlap with "Onay, ret ve değişiklikler işlem geçmişinde sakla…" and the "Çözümlenmemiş uyumsuzlukları kesinleşen saymama" switch; on mobile the bubble covers "Mal Kabul" in a row.
Evidence: F: shots/02_home.png, shots/p7_Parame.png, shots/32_mobile_list.png.
Fix: Bottom padding equal to the button height, or move it to header/footer.

### M76 · Minor · Daily user
Source: F C49
Claim: Records search finds nothing by sicil and does not match names typed without Turkish characters.
Repro: fresh page · Destek kayıtları → type "1006", then "Bora Sahin", then "Selin aydin".
Look for: "0 destek kaydı" for all three; "bora şahin" gives "7 destek kaydı".
Evidence: F: s35 output.
Fix: Index sicil; fold Turkish characters on both sides.

### M77 · Minor · Daily user
Source: F C50
Claim: A reversed date filter silently shows "0 destek kaydı".
Repro: fresh page · Destek kayıtları → start 12.12.2026, end 10.12.2026.
Look for: "0 destek kaydı", no message.
Evidence: F: s35 output.
Fix: Swap the dates or show "Bitiş, başlangıçtan önce olamaz".

### M78 · Minor · Daily user
Source: F C51
Claim: On an approval card for a multi-person record, puantaj warnings are listed without names.
Repro: fresh page · create Mal Kabul → Toplama, Vardiya A on 13.12.2026, Can Demir + Bora Şahin, Gerçekleşen → role Ayşe · Toplama → Onay kutusu.
Look for: "Puantaj verisi yok · Puantaj verisi yok".
Evidence: F: s16 output.
Fix: Prefix each warning with the person's name.

### M79 · Minor · UI designer
Source: F C52
Claim: The receiving department is "Destek alan bölüm" in the form and "DESTEK YAPILAN" in the detail view.
Repro: fresh page · Yeni destek (label) → Kapat → open a record.
Look for: the two labels.
Evidence: F: s8 and s11 output.
Fix: "Destek alan bölüm" in both.

### M80 · Minor · UI designer (TR format)
Source: F C53
Claim: Day numbers are zero-padded in some places and not in others.
Repro: fresh page · Onay kutusu vs Destek kayıtları.
Look for: "Onaya gönderildi: 07 Ara 01:40", "08 Ara 13:40" vs "8 Ara · 07:00–15:30".
Evidence: F: page_1.txt, page_0.txt.
Fix: One `d MMM` formatter.

### M81 · Minor · Manager (Excel)
Source: F C55
Claim: Exported workbooks have no formatting: no bold headers, default widths, no freeze pane, no autofilter, no row stating period or filters.
Repro: fresh page · Raporlar → Tümünü Excel'e aktar → any sheet.
Look for: `A1.font.b = False`, `column_dimensions = {}`, `freeze_panes = None`, `auto_filter.ref = None` on all 13 sheets; period only in the file name.
Evidence: F: dl/destek-raporlari-2026-11-16_2026-12-15.xlsx.
Fix: Title row (report, period, filters, created by/when), bold frozen headers, autofilter, fitted widths.

### M82 · Minor · Daily user
Source: F C56
Claim: Several forms rely on the browser's native validation bubble instead of app inline errors; invalid parameter values are silently not saved.
Repro: fresh page · Dönem yönetimi → Dönem aç → empty "Açılış gerekçesi" → Dönemi aç; Parametreler → Otomatik onay süresi 0, Geriye dönük giriş -5 → Parametreleri kaydet → reload.
Look for: browser tooltip ("Please fill out this field." in an English browser); no toast in Parametreler, validationMessage "Value must be greater than or equal to 1.", values 7 / 24 / 7 after reload.
Evidence: F: shots/28_donem.png, s40 output.
Fix: Same inline error and toast pattern as the record form.

### M83 · Minor · Daily user
Source: F C57
Claim: The new-support form allows the same department as giver and receiver and only complains on submit; the bulk form already removes the giver from the receiver list.
Repro: fresh page · Yeni destek → veren Mal Kabul, alan Mal Kabul → Onaya gönder; compare Toplu giriş.
Look for: both selects "Mal Kabul · IST", error "Destek veren ve alan bölüm farklı olmalı."; Toplu giriş lists only "Sevkiyat, Mal Kabul, Stok Kontrol" when giver is Toplama.
Evidence: F: shots/08_same_dept.png, s9 and s18 output.
Fix: Filter the giver out of the receiver options.

### M84 · Minor · UI designer
Source: F C58
Claim: The "TÜR" column repeats the head count already shown in "PERSONEL".
Repro: fresh page · Destek kayıtları.
Look for: "… CD BŞ 2 kişi | Gerçekleşen 2 kişi".
Evidence: F: page_0.txt, shots/02_home.png.
Fix: Show net hours there ("Gerçekleşen · 15:00 sa").

### M85 · Minor · Manager
Source: F C59
Claim: The Bölüm report counts each rejected or pending record for both giver and receiver under the same column name, so the column total is double the real number.
Repro: fresh page · Raporlar → Son 30 gün → Birim raporu vs Dönem özeti.
Look for: "Reddedilen" 4 + 2 + 4 + 0 = 10 vs Dönem özeti "Reddedilen 5"; "Onay bekleyen" 2 + 1 + 2 + 1 = 6 vs 3.
Evidence: F: rep_Birim .txt vs rep_Dönem .txt.
Fix: Split "(veren olarak)" / "(alan olarak)" or footnote double counting.

---

## Hypotheses
(not verified; from both reviewers, deduplicated)

- Is 7 calendar days the right default for auto-approval? Shift support is usually confirmed within 24–48 h, and a 7-day window can cross the monthly puantaj/payroll cut-off; a "dönem kapanışından önce otomatik onay" option may be needed. (P, F)
- How does a "Planlanan" record become "Gerçekleşen"? No visible conversion step; if nobody converts it, approved planned support never becomes "Kesinleşen". Turning planned into actual (a routine step) should probably not reset approval, though edits that send approved records back to "Onay bekliyor" may otherwise be correct. (P, F; see M14, M27)
- Is daily cross-city lending (Stok Kontrol in Bursa → İstanbul, DST-0013, 0018, 0031, 0037) realistic, or should cross-site support require travel/transport fields? (P; see M53)
- Should the giving department be able to withdraw a support the receiver already approved, without the receiver's consent? (P; see M16)
- Is approval by the receiving department alone enough, or should the giver's supervisor confirm the actual hours? (P)
- Is "Ret oranı" useful as a headline KPI? It may push managers to approve everything; "geç giriş" ranking may blame the entering clerk instead of the late request. (P)
- Are 30-minute shift overlaps (A ends 15:30 / C starts 23:30, B ends 00:00) intended handover time? Supports spanning two shifts are filed as "Vardiyasız". (P)
- Should support be costed (hourly rate × hours) for charge-back between departments? (P)
- Daily totals across own work + support (e.g. 15:30–00:00 after a 07:00 start) may exceed 11 h with no check (P, not tested; related M10, M66).
- The admin's Onay kutusu does not list records the admin created (DST-0039 stayed in Ayşe's inbox only); maybe intended four-eyes separation, but unexplained, and the admin's "Onay bekleyen" card counts them. (F)
- Shift definitions deduct "yemek 30 + çay 30 dk" (60 min); in many Turkish workplaces short tea breaks count as working time and only the meal break is unpaid. (F)
- Attendance is reduced to İşe geldi / İşte değil; izinli, raporlu, hafta tatili and resmi tatil usually need to stay distinct for reconciliation. (F)
- Native date/time inputs showed MM/DD/YYYY and AM/PM in an en-US Chromium; users on English-locale PCs will see US format despite `lang="tr"`. (F)
- "Pazarları atla" is the only weekend option in bulk entry; a per-weekday picker may fit warehouses better. (F)
- Dashboard sidebar badge "2" contrast 4.21:1 at 12 px (rgb(95,107,106) on rgb(207,230,220)), just under WCAG AA. (F)
- "Demodan çık" leaves without confirmation; the landing page offers "Continue where you left off", so likely fine. (F)
- Not checked: e-mail reminder draft detail view; behaviour with "Puantaj ihlalinde girişi engelle" turned on (F); a real browser print dialog, e-mail sending (P); dialogs at 390 px one by one (P).
