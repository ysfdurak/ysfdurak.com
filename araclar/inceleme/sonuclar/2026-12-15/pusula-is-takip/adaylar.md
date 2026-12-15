# Pusula · merged candidates (P + F), not verified

Merged from `/tmp/claude-0/review/pusula/P/candidates_P.md` (pattern reviewer, 46 candidates) and `/tmp/claude-0/review/pusula/F/candidates_F.md` (free reviewer, 44 candidates) following `merge.md`.

**Base URL for every repro: http://localhost:8081/**. Do not use http://127.0.0.1:8081/: there the demo button gives 403 (that is itself M2).
"Fresh demo" = new browser context → open http://localhost:8081/ → click "Örnek veriyle dene".
**Only the first save in a demo workspace works** (M1). Any repro that writes (add, Başlat, status, revize, member, blocker) must start from a fresh demo and use exactly one save, unless the repro is about the second save itself.

Evidence prefixes: `P:` = `/tmp/claude-0/review/pusula/P/` (screens in `s/`, exports in `dl/`, run in `evidence/`); `F:` = `/tmp/claude-0/review/pusula/F/`.
Viewports: P used 1350 px, F used 1366×900; phone 390×844 for both.

---

### M1 · Blocker · Daily user / Chaos user
Source: P C1, F C2
Claim: In a fresh demo workspace only the first change saves. Every later change (quick-add, Yeni iş, Başlat, status change, "Yeniden aç") fails with "Engel görevi aynı projede olmalı." (EN: "The blocker task must be in the same project."), 400 on POST /api/workspace, and a page reload does not fix it.
Repro: http://localhost:8081/ · 1350/1366 · 1) fresh demo 2) Benim panom → "Hızlı iş ekle" "Birinci iş" + Enter (or Yeni iş → "İlk iş" → İşi oluştur) → 200 3) add "İkinci iş" the same way 4) İş listesi → Başlat on any card 5) reload, add "Üçüncü iş". Same with "Yeniden aç" on two completed cards in İş listesi → Tamamlanan (second one fails).
Look for: from step 3 on: inline/red toast "Engel görevi aynı projede olmalı."; text stays in the input / dialog stays open; Benim panom counter stays 1; card unchanged after Başlat; network 400 `{"error":"Engel görevi aynı projede olmalı."}`. F's status-change run: 200, 400, 400.
Evidence: P: S_myboard_after_add.png, EN_error.png, evidence/shots/step-046.png, flow2.py log. F: s8 output ("İlk iş True / İkinci iş False (400 …)"), s10 output, 10_start.png. F: the patch only contained the new task (`project:"", depends:[]`); the first write's response has `"removed":["p1","p16","p37","p39","p42",…]` (22 closed tasks archived); open blocker e2 (`task:"p42"`, project karar-odasi) points at archived p42.
Fix: do not validate untouched blockers against archived tasks (or keep archived tasks in the lookup); resolve or keep blockers whose task gets archived; validate only the records in the patch. Add a test "two consecutive writes in a fresh demo succeed".

### M2 · Blocker (F) / Minor (P) · First-time visitor
Source: P C41, F C1
Claim: Opening the app at http://127.0.0.1:8081/ and clicking "Örnek veriyle dene" returns an error page (403), so no demo workspace is created; localhost works.
Repro: **http://127.0.0.1:8081/** (this one intentionally on 127.0.0.1) · 1366×900 · open URL → click "Örnek veriyle dene". Compare with the same steps on http://localhost:8081/.
Look for: URL `/demo/misafir`, heading "İstek reddedildi", text "Demo isteği başka bir siteden geldi."; console 403.
Evidence: P: look.py first run log. F: 51_127_demo.png; landing has `<meta property="og:url" content="http://localhost:8081/">`, so the origin check only accepts the configured host.
Fix: compare Origin against the request Host (or an allow-list incl. 127.0.0.1 and the public host), or redirect to the canonical host before the demo button; on reject show "Bu adresi kullanın: …".

### M3 · Blocker (F) / Major (P) · Team lead / Admin / Chaos user
Source: P C5, F C7
Claim: "Üye ekle" with an existing member's email in different letter case ("YUSUF@example.test") shows "Ekip üyesi kaydedildi", adds nobody and silently overwrites the existing member: name (Yusuf Durak → Ayşe Yılmaz, keeping his 49 tasks, and all 5 team cards then say "Yönetici: Ayşe Yılmaz") and department (empty Bölüm wipes "Operasyon" → "Bölüm belirtilmedi").
Repro: http://localhost:8081/ · 1366×900 · fresh demo → Ekipler → Üye ekle → Ad soyad "Ayşe Yılmaz", E-posta "YUSUF@example.test", Bölüm "Sevkiyat" → Üyeyi ekle. Variant (P): Ad soyad "Yusuf Durak", same email, Bölüm empty.
Look for: toast "Ekip üyesi kaydedildi"; list still "2 aktif ekip üyesi"; card "Ayşe Yılmaz · Sevkiyat · yusuf@example.test · 49 açık iş"; team cards "Yönetici: Ayşe Yılmaz". Variant: Yusuf Durak card "Bölüm belirtilmedi" (was "Operasyon").
Evidence: P: C_dup_member.png, dup.py log. F: 47_uye_dup.png, 47_crop.png, s24 output.
Fix: normalise emails to lower case and reject duplicates with "Bu e-posta zaten Yusuf Durak'a ait"; never update an existing member from the add form.

### M4 · Major · Daily user
Source: P C2
Claim: When a save fails (M1), the success toast "İş eklendi; aynı satırdan devam edebilirsin." is still shown together with the error.
Repro: http://localhost:8081/ · 1350 · fresh demo → quick-add "Birinci iş" Enter → quick-add "İkinci iş" Enter.
Look for: status region contains both "Engel görevi aynı projede olmalı." and "İş eklendi; aynı satırdan devam edebilirsin." at once.
Evidence: P: S_myboard_after_add.png (green toast over the input + red error below).
Fix: clear the previous success toast when a new submit starts.

### M5 · Major · Decision-maker / Manager
Source: P C3, F C3
Claim: The first save of any unrelated change archives 22 closed tasks and silently removes them from all counts, although Arşiv says archived tasks are "Silinmez; raporlarda sayılır". Ekip panosu "108 toplam iş / Tamamlandı 57 / İptal 2" → "86 / 37 / 0"; project ysfdurak.com "8/15 iş tamamlandı %53" → "7/14 %50"; İş listesi header "Tümü 108 / Tamamlanan 57" → "Tümü 86 / Tamamlanan 38" even when the change was completing a task (should be 58).
Repro: http://localhost:8081/ · 1350 · 1) fresh demo; note Ekip panosu → "Dağılım ve teslim takvimi", Diğer araçlar → Projeler → ysfdurak.com, İş listesi header 2) one save: İş listesi → first "Revize et" → "Yarın" → reason → Kaydet (or: search "Search Console", Enter, drawer status → Tamamlandı) 3) revisit those screens and Diğer araçlar → Arşiv.
Look for: "86 toplam iş", "Tamamlandı 37", "İptal 0"; ysfdurak.com "7/14 iş tamamlandı %50" (6→5 Geciken is expected from the revize; 8/15→7/14 is not); İş listesi "Açık işler 48 | Tümü 86 | Tamamlanan 38"; Arşiv "22 iş". F: "Tamamlanan · Son 7 günde" goes 0→1 correctly at the same time, so adjacent screens show two different "Tamamlanan".
Evidence: P: s/A_team_after.png, s/A_arsiv_after.png; JSON export 108 → 86 tasks, 22 missing ids all done/cancelled (dl/tr_pusula-isler.json vs dl/after_revize.json). F: s20 output LIST HEAD before/after.
Fix: count archived closed tasks in totals, project progress and status distribution (or label them "panodaki işler, arşiv hariç" and show the archived count beside them); do not change totals as a side effect of an unrelated edit.

### M6 · Major · Manager
Source: F C4
Claim: The Excel export drops from 108 rows to 86 after any single change, although Settings/Arşiv say archived tasks are "Silinmez; raporlarda sayılır". (P saw the same drop in the JSON export, see M5 evidence.)
Repro: http://localhost:8081/ · 1366×900 · fresh demo → İş listesi → Excel'e aktar → Başlat on the first card → Excel'e aktar again.
Look for: first file 108 data rows (57 Tamamlandı, 2 İptal); second 86 rows (37 Tamamlandı, 0 İptal).
Evidence: F: xl_before.xlsx vs xl_after.xlsx (openpyxl counts in s23 output); Arşiv text "Silinmez; raporlarda sayılır… 22 iş".
Fix: include archived tasks in the export (an "Arşiv" sheet or "Arşivde" column), or change the claim.

### M7 · Major · Decision-maker
Source: P C4
Claim: Before any change, Arşiv shows "Henüz arşive taşınmış iş yok." although 20 tasks were completed more than 30 days ago and the page says closed tasks move there after 30 days.
Repro: http://localhost:8081/ · 1350 · fresh demo → Diğer araçlar → Arşiv; then İş listesi → Excel'e aktar, column "Tamamlanma".
Look for: Arşiv "0 iş / Henüz arşive taşınmış iş yok."; Tamamlanma 27 Eki – 13 Kas 2026 for 20 rows (today 15 Ara).
Evidence: P: s/S_Arşiv.png, dl/tr_pusula-portfoy-yol-haritasi-2026-12-15.xlsx.
Fix: run the archive rule on load (or show "Arşive taşınacak: 20 iş"), not only on the next save.

### M8 · Major · Manager
Source: F C5
Claim: An open blocker disappears from the Engeller screen after the first change in the workspace, although it was never resolved.
Repro: http://localhost:8081/ · 1366×900 · fresh demo → Diğer araçlar → Engeller (3 cards, incl. "Raf ve ekipman ölçüleri için gereken standartlar (EN 15620 vb.) ücretli · Depo Karar Odası") → İş listesi → Başlat on any card → Engeller again.
Look for: only 2 cards ("Sunucu güncellemesi…", "Önce diğer projeler bitecek"); JSON export still has e2 `"resolved": false`.
Evidence: F: s22 vs s23 ENGELLER output; export_pusula-isler.json blockers.
Fix: keep open blockers listed when their task is archived, flagged "bağlı iş arşivde", or do not archive tasks with open blockers.

### M9 · Major · Decision-maker / Manager
Source: P C9, F C6
Claim: Blocker counts disagree: Engeller lists 3 open blockers ("Çözüm bekliyor"), but project cards and Ekip panosu count 2; the third ("Raf ve ekipman ölçüleri … EN 15620") belongs to Depo Karar Odası, whose only tasks are cancelled, and that project shows "0 Engelli".
Repro: http://localhost:8081/ · 1350 · fresh demo (no save) → Diğer araçlar → Engeller; → Projeler (Depo Karar Odası card) / Ekip panosu → Proje özeti; Ekip panosu → Statü panosu filter chips.
Look for: Engeller 3 × "Çözüm bekliyor"; "Bağlı işi aç" on the Depo one opens a task with status "İptal"; Depo card "Tüm işler iptal … 0/0 iş tamamlandı | %0 | 0 Açık | 0 Geciken | 0 Engelli"; chip "Engelli 2"; sum of "Engelli" over 36 project cards = 2.
Evidence: P: s/S_Engeller.png, s/S_depo_task.png, projeler.txt. F: s12 PROJE output, s22 ENGELLER output.
Fix: count blockers the same way everywhere (incl. project-level blockers in "Engelli"); when a task is cancelled, close or flag its blockers ("İptal edilen işe bağlı").

### M10 · Minor · Designer
Source: P C42, F C6 (second half)
Claim: A project whose tasks are all cancelled shows "0/0 iş tamamlandı %0".
Repro: http://localhost:8081/ · 1350 · fresh demo → Diğer araçlar → Projeler (or Ekip panosu → Proje özeti) → Depo Karar Odası.
Look for: "Tüm işler iptal · 0/0 iş tamamlandı · %0".
Evidence: P: projeler.txt. F: s12 PROJE output.
Fix: show "—" and "2 iş iptal edildi" instead of %0.

### M11 · Major · Daily user
Source: P C8, F C17, F C19
Claim: In the blocker forms ("Engel ekle" on Engeller, and "Engel kaydı" opened from a task), "Bağlı iş" is a flat, unsearchable list of every task (≈109, incl. completed and cancelled) that ignores the chosen "Proje", and Proje can differ from the task's project. Saving a mismatch fails with a message that does not name the real rule: "Göreve bağlı açık engeli önce çözün." (Engeller path) or "Engel görevi aynı projede olmalı." (task path).
Repro: http://localhost:8081/ · 1350 · fresh demo (the save attempt must be the first write, otherwise M1's error masks it) → a) Diğer araçlar → Engeller → Engel ekle → Proje "Pusula" → Engel "Sunucu erişimi bekleniyor" → Bağlı iş "ysfdurak.com · VPS kurulumu…" → submit. b) separate fresh demo: open "Vaka notlarını tamamla" → Engel / bekleme bildir → "Engel var: …" → Proje "Pusula" → title → Kaydet.
Look for: Bağlı iş still lists "ysfdurak.com · …" after choosing Pusula; options include "… İlk sürüm (claude.ai)" (Tamamlandı) and "İşbaşı Simülasyonu · 4 haftalık omurga" (İptal); a) "Göreve bağlı açık engeli önce çözün." b) "Engel görevi aynı projede olmalı.", POST 400; dialog stays open.
Evidence: P: s/E_cross_project.png, engelform.py log. F: 35_blocker_mismatch.png, s18 field dump, s19 output.
Fix: when opened from a task, lock Proje to the task's project; filter Bağlı iş to open tasks of the chosen project (searchable combobox); show the real rule ("Bağlı iş seçilen projede olmalı").

### M12 · Major · First-time visitor
Source: P C11, F C12
Claim: The sample workspace assigns nothing to the demo user, so the landing screen Benim panom is empty with zero counters while all 49 open tasks belong to "Yusuf Durak".
Repro: http://localhost:8081/ · 1350 · fresh demo (lands on Benim panom); then Ekipler.
Look for: sidebar "Benim panom 0"; "Bugün öncelik vereceklerim 0 iş · Bu görünümde iş yok."; KPIs "Açık iş 0 / Geciken 0 / Bugün teslim 0 / Tamamlanan 0"; Ekipler "Misafir … 0 açık iş", "Yusuf Durak … 49 açık iş".
Evidence: P: s/S2_after_demo.png, s/S_Ekipler.png. F: 03_mypanel.png, 04_2_Ekipler.png.
Fix: seed the guest with 4–6 tasks (one due today, one overdue, one with a checklist, one blocked), or land the demo on Ekip panosu.

### M13 · Major · First-time visitor / Field expert
Source: P C12, F C13
Claim: Sample dates are fixed, not relative to today: 42 of 49 open tasks are overdue (85.7%, termin 18 Kas – 11 Ara), nothing is due today and "Tamamlanan · Son 7 günde" is 0.
Repro: http://localhost:8081/ · 1350 · fresh demo → Ekip panosu.
Look for: "Açık iş 49 · Geciken 42 · Bugün teslim 0 · Tamamlanan 0 Son 7 günde"; "42 geciken iş var."; teslim takvimi shows 5 only on Cum 18; all "Bugün öncelik vereceklerim" rows dated 18 Kas – 11 Ara.
Evidence: P: s/S3_ekip_panosu.png; Excel export 39 Başlanmadı + 3 Devam = 42 rows Gecikti "Evet". F: 04_0_Ekip_panosu.png.
Fix: generate seed dates relative to today at demo creation (3–5 overdue, several due this week, recent completions).

### M14 · Major · First-time visitor / Domain expert
Source: F C14 (main part); see also Hypothesis on real names
Claim: The "örnek veri" is a personal developer portfolio rather than a company team: workspace "Portföy yol haritası", tasks like "ysfdurak.com · LinkedIn tanıtım gönderisi", "Fikir · Muhtar (komedi oyunu)", decisions like "Mülakatta en çok sorgulanacak yer projenin kime ait olduğu… kodu Claude ile yazdım."
Repro: http://localhost:8081/ · 1366×900 · fresh demo → Ekip panosu; Diğer araçlar → Kararlar.
Look for: the quoted strings.
Evidence: F: s3 and s22 Kararlar output; export_pusula-isler.json.
Fix: replace with a fictional company (e.g. a warehouse/operations team of 5–8 people, teams Sevkiyat, Mal kabul, Kalite).

### M15 · Minor · First-time visitor
Source: P C24, F C14 (authoring-note part)
Claim: Sample task descriptions contain authoring notes: "Tarih yaklaşıktır: konuşma notlarındaki güne göre. Termin geriye dönük verildi: gerçekleşen bitiş günü."
Repro: http://localhost:8081/ · 1350 · fresh demo → Diğer araçlar → Engeller → "Bağlı işi aç" on the Rampa Krizi blocker (or JSON export, task p1).
Look for: that text under "Yapılacak iş".
Evidence: P: s/S_engel_task2.png, engel.py log. F: export_pusula-isler.json task p1 description.
Fix: clean seed descriptions.

### M16 · Major · Daily user
Source: P C10
Claim: On Benim panom (guest with 0 tasks) the "Dağılım ve teslim takvimi" section shows whole-team numbers: "108 toplam iş" and "Yusuf Durak 42 geciken 49".
Repro: http://localhost:8081/ · 1350 · fresh demo → Benim panom → tab "Ekip havuzu" (or Ortak işler / Takip ettiklerim) → read below.
Look for: KPI "Açık iş 0", then "STATÜ DAĞILIMI … 108 toplam iş … Başlanmadı 46" and "Ekipte iş dağılımı … Yusuf Durak 42 geciken 49".
Evidence: P: "V_Benim_Ekip h.png", views2.py log.
Fix: scope the section to "bana atanan" on Benim panom, or title it "Ekibin tamamı" and move it to Ekip panosu.

### M17 · Major · Decision-maker
Source: P C13
Claim: "Zamanında tamamlanan" shows 36/36 for the last 30 days next to 42 overdue open tasks; the on-time rate ignores late, unfinished work.
Repro: http://localhost:8081/ · 1350 · fresh demo → Ekip panosu → period "Son 30 gün" → "Dağılım ve teslim takvimi".
Look for: "İlk termine göre 36/36", "Güncel termine göre 36/36" while "Geciken 42".
Evidence: P: s/K_30gun.png, misc2.py log; export: 56 completed with termin, all ≤ termin.
Fix: show "Termini geçmiş açık iş: 42" next to the ratio, or define the rate over tasks due in the period.

### M18 · Major · Field expert
Source: P C14
Claim: The "Fikir havuzu" project (unscheduled ideas) has 8 tasks all counted "Geciken" and is among the "25 müdahale gerekiyor" projects.
Repro: http://localhost:8081/ · 1350 · fresh demo → Diğer araçlar → Projeler → last card "Fikir havuzu".
Look for: "Beyin fırtınasından kalan ve sırası gelmemiş fikirler." · "0/8 iş tamamlandı %0 · 8 Açık · 8 Geciken" · "Gecikme var".
Evidence: P: s/S_Projeler.png, projeler.txt.
Fix: ideas without commitment get no termin (or a "Fikir" type excluded from overdue).

### M19 · Major (P) / Minor (F) · Daily user
Source: P C15, F C15, F C21
Claim: The blocker/waiting action has several labels and one reads like a status: Ekip panosu rows show "Engel / bekleme" on every row (a task with a real open blocker looks identical), İş listesi cards say "Engel / bekleme bildir", and the task drawer has both "Engel / bekleme bildir" and "+ Engel bildir".
Repro: http://localhost:8081/ · 1350 · fresh demo → Ekip panosu (Bugün öncelik vereceklerim) → İş listesi → open any task. Optional (one save): add a blocker to "Vaka notlarını tamamla" (steps as M23) and compare its row.
Look for: `<button class="text-button">Engel / bekleme</button>` on all 42 rows; card `<button class="text-button card-wait-action">Engel / bekleme bildir</button>`; drawer "Engel / bekleme bildir" and "+ Engel bildir"; the blocked row identical to others.
Evidence: P: s/S3_ekip_panosu.png, s/S_detail.png, nav.py outerHTML log. F: s12 ENGEL OUTER, s19 BOARD output, 23_m_detail.png, 13_detail.png.
Fix: one verb label ("Bekliyor olarak işaretle" / "Engel bildir"), one entry point (or clearly different names), and a distinct "Engelli" chip when a blocker is open.

### M20 · Major · Daily user
Source: P C7
Claim: In "Termini revize et", clicking a preset ("Yarın") changes "Mevcut termin" to the new, unsaved date.
Repro: http://localhost:8081/ · 1350 · fresh demo → İş listesi → first card "Revize et" (ysfdurak.com · Search Console) → click "Yarın" (do not save).
Look for: "Mevcut termin 16 Ara 23:59" (before: "18 Kas 23:59").
Evidence: P: s/R_revize_noreason.png, revize2.py log.
Fix: keep "Mevcut termin" bound to the saved value; show the new one under "Yeni termin".

### M21 · Major · Daily user
Source: P C29, F C8
Claim: A new task with a past Termin cannot be saved: the hidden Başlangıç defaults to now and the error says "Bitiş zamanı başlangıçtan önce olamaz." (the form never uses "Bitiş zamanı").
Repro: http://localhost:8081/ · 1350 · fresh demo → Yeni iş → "Test" → Termin 01.01.2020 10:00 (F: 10.12.2026 17:00) → İşi oluştur.
Look for: "Bitiş zamanı başlangıçtan önce olamaz.", form stays open, POST 400; Başlangıç only inside collapsed "Diğer seçenekler" (plannedStart = now, e.g. 2026-12-15T01:4x).
Evidence: P: form3.py log. F: s6 output (T1), s4/s16 output.
Fix: default Başlangıç to min(now, termin) (or empty) and show the task as overdue; otherwise say "Termin, başlangıç tarihinden (15 Ara 01:51) önce olamaz" and open/mark Başlangıç.

### M22 · Major · Chaos user / Daily user
Source: P C30, F C9
Claim: The estimate field ("Tahmini süre" / "Planlanan toplam emek", `estimatedMinutes`) accepts −30 and 99 999 999; on save the only feedback is the generic "İstek işlenemedi." with no field marked.
Repro: http://localhost:8081/ · 1350 · fresh demo → Yeni iş → title "Test" → Diğer seçenekler → estimate "-30" → İşi oluştur.
Look for: field still "-30" after blur; no `min`, `checkValidity()` true; "İstek işlenemedi."; 400 POST /api/workspace.
Evidence: P: form2.py/form3.py logs, s/F_after_submit_phone.png. F: 08_after_create.png, s6 T6/T7 output.
Fix: `min="0"` and a max (e.g. 10 000 dk) on the input, field message ("0–10 000 dakika"), focus the field.

### M23 · Major (F) / Minor (P) · Manager
Source: P C38, F C10
Claim: Excel export "Bekleme / engel notu" (column O) is empty on every row, even tasks with open blockers (seed or newly added); "Gecikti" is "Evet" or blank, never "Hayır".
Repro: http://localhost:8081/ · 1350 · a) fresh demo → İş listesi → Excel'e aktar (seed blockers). b) separate fresh demo, one save: search "Vaka notlarını tamamla" → Enter → Engel / bekleme bildir → "Engel var…" → "Müşteri onayı bekleniyor (Ahmet Bey)" → Kaydet → İş listesi → Excel'e aktar.
Look for: column O empty for "ysfdurak.com · LinkedIn tanıtım gönderisi" and "Rampa Krizi · Hikâyeyi baştan kendim yazmak" (seed, p12/p47) and for "ysfdurak.com · Vaka notlarını tamamla" while its card shows "! 1 engel / ön koşul · Müşteri onayı bekleniyor (Ahmet Bey)"; column I blank on 66 rows.
Evidence: P: dl/tr_pusula-portfoy-yol-haritasi-2026-12-15.xlsx. F: export_after_blocker.xlsx, s19 output, export_pusula-portfoy-yol-haritasi-2026-12-15.xlsx.
Fix: export open blocker title/owner and waiting reason (or an "Açık engel" column); write "Hayır" when not overdue.

### M24 · Minor (P) / Major (F) · Daily user
Source: P C34, F C11
Claim: Global search does not fold Turkish letters: "isbasi" and "ISBASI" give "Eşleşen iş yok." while "işbaşı" finds 2 tasks and the project.
Repro: http://localhost:8081/ · 1350 · fresh demo → search icon (Genel aramayı aç) → "isbasi", "ISBASI", then "işbaşı".
Look for: "EŞLEŞEN İŞLER / Eşleşen iş yok." vs "İşbaşı Simülasyonu · 4 haftalık omurga …".
Evidence: P: search.py log. F: s12 SEARCH outputs, 15_search_upper.png.
Fix: normalise ı/i/İ, ş/s, ç/c, ğ/g, ö/o, ü/u (tr-TR lower-case) on query and index.

### M25 · Major · English user
Source: P C17
Claim: In English, the Settings archive block is untranslated Turkish.
Repro: http://localhost:8081/ · 1350 · fresh demo → English → Settings.
Look for: "Arşiv", "Kapanan işler bu süre sonunda panodan arşive taşınır…", "Kapanan işleri arşive taşı", "7 gün sonra / 30 gün sonra / 90 gün sonra", "Arşivi aç".
Evidence: P: s/EN_Settings.png, en.json.
Fix: translate ("Archive", "Move closed tasks to archive", "after 7 days", "Open archive").

### M26 · Major · English user
Source: P C20
Claim: Switching language jumps back to Benim panom (My board) from any screen.
Repro: http://localhost:8081/ · 1350 · fresh demo → Ekipler (or İş listesi) → English.
Look for: heading "My agenda for today.", active nav "My board", not Teams.
Evidence: P: en2.py / en.py logs.
Fix: keep the current view when re-rendering.

### M27 · Major · Phone user
Source: P C22
Claim: At 390 px there is no language switch and no sign-out: the "Diğer araçlar ve ayarlar" menu lists only Projeler, Kararlar, Engeller, Arşiv, Ayarlar, Çalışma alanı ekle, and Ayarlar has neither.
Repro: http://localhost:8081/ · 390×844 · fresh demo → top-right menu → Ayarlar.
Look for: no visible "English"/"Türkçe" or "Oturumu kapat" (desktop sidebar has both).
Evidence: P: s/P_menu.png, s/P_settings.png, phone2.py/phone3.py logs.
Fix: add "English" and "Oturumu kapat" to the phone menu.

### M28 · Major · Decision-maker
Source: P C27
Claim: Every team card says "Yönetici: Yusuf Durak", while the people directory lists Yusuf Durak as "Ekip üyesi" and the guest as "Yönetici".
Repro: http://localhost:8081/ · 1350 · fresh demo → Ekipler.
Look for: 5 × "2 aktif kişi · Yönetici: Yusuf Durak"; directory "Misafir … Yönetici", "Yusuf Durak … Ekip üyesi".
Evidence: P: s/S_Ekipler.png.
Fix: different names ("Ekip lideri" on team cards vs "Alan yöneticisi" role), as English does ("Lead" vs "Admin").

### M29 · Minor · Admin
Source: P C6
Claim: A second team with an existing name is accepted ("Öğrenme" twice).
Repro: http://localhost:8081/ · 1350 · fresh demo → Ekipler → Ekip oluştur → "Öğrenme" → Kaydet.
Look for: toast "Ekip tanımı kaydedildi"; two cards named "Öğrenme".
Evidence: P: dup.py log.
Fix: reject duplicates (case/diacritic-insensitive) with "Bu adla bir ekip var".

### M30 · Minor · Accessibility user
Source: P C16
Claim: Ekip panosu row buttons "Başlat", "Tamamla", "Engel / bekleme" have no task in their accessible name (42 identical "Başlat"), unlike "Revize et" (aria-label "… terminini revize et").
Repro: http://localhost:8081/ · 1350 · fresh demo → Ekip panosu → inspect a row.
Look for: `<button class="button small-button">Başlat</button>` without aria-label in `.focus-queue-end`.
Evidence: P: nav.py outerHTML log ("focus-queue-list").
Fix: aria-label="<task title>: Başlat".

### M31 · Minor · English user
Source: P C18
Claim: English project cards show the percent sign before the number ("%53").
Repro: http://localhost:8081/ · 1350 · fresh demo → English → Other tools → Projects.
Look for: "8/15 tasks completed  %53".
Evidence: P: en.json (Projects).
Fix: locale formatting ("53%").

### M32 · Minor · Decision-maker
Source: P C19
Claim: Every project card says "Proje hedefi belirlenmedi" although it shows the project's goal sentence; the English line is "No project target date" (the missing thing is the date).
Repro: http://localhost:8081/ · 1350 · fresh demo → Diğer araçlar → Projeler → ysfdurak.com; switch English.
Look for: TR "Projeleri tek yerde göstermek… / Proje hedefi belirlenmedi"; EN "No project target date"; JSON export "goal" filled, "date": "".
Evidence: P: s/S_Projeler.png, en.json, dl/tr_pusula-isler.json.
Fix: TR "Hedef tarih belirlenmedi".

### M33 · Minor · Manager
Source: F C43
Claim: In Proje özeti all 36 projects show "Proje hedefi belirlenmedi" and 25 are "müdahale gerekiyor", so the sample does not demonstrate the feature.
Repro: http://localhost:8081/ · 1366×900 · fresh demo → Ekip panosu → Proje özeti.
Look for: "36 proje · 25 müdahale gerekiyor · 5 tamamlandı"; repeated "Proje hedefi belirlenmedi".
Evidence: F: 14_proje_ozeti.png, s12 PROJE output.
Fix: give sample projects goals and target dates.

### M34 · Minor · Daily user
Source: P C21
Claim: Screens have no own URL: reload on Ekipler returns to Benim panom, the address stays "/".
Repro: http://localhost:8081/ · 1350 · fresh demo → Ekipler → reload.
Look for: URL "http://localhost:8081/" before and after; Benim panom heading after reload.
Evidence: P: reload.py log.
Fix: hash or path per screen (#/ekipler), restored on load.

### M35 · Minor · First-time visitor
Source: P C23, F C34
Claim: Internal deployment notes are shown to users.
Repro: http://localhost:8081/ · 1350 · fresh demo → Ekipler (bottom); Kullanım rehberi (?); Ekipler → Üye ekle.
Look for: "Üye tanımı iş atamasını sağlar. Bu özel yayına giriş için site paylaşım erişimi de verilmelidir."; "Bu yayının gerçek veri ve çok kullanıcılı kurulum sınırlarını ekip yöneticisiyle netleştir."; "Bu tanım davet e-postası göndermez. Siteye giriş erişimi ayrıca açılmalı."
Evidence: P: s/S_Ekipler.png, s/M_guide.png, dup.py log. F: s3 Ekipler output, s12 REHBER output.
Fix: rewrite for the customer ("Eklediğin kişi Google hesabıyla giriş yaptığında bu alanı görür" / "Üyeye giriş bağlantısını sen iletmelisin").

### M36 · Minor · Designer
Source: P C25
Claim: A decision card shows an empty "Etkisi:" line.
Repro: http://localhost:8081/ · 1350 · fresh demo → Diğer araçlar → Kararlar → '"Neden?" motoru … Rampa çizelgeleme optimizasyonu yapılmayacak'.
Look for: "Etkisi: " followed by nothing, then "Düzenle".
Evidence: P: s/S_Kararlar.png.
Fix: hide the label when empty or show "Etkisi yazılmadı".

### M37 · Minor · First-time visitor
Source: P C26, F C31
Claim: Retention texts contradict: landing says a Google workspace lasts "birkaç gün", the in-app banner says "7 gün", and `/api/session` for a guest returns `expires` = created + 24 h with `ttlDays: 7`. The landing also invites a first-time visitor to "kaldığın yerden devam et".
Repro: http://localhost:8081/ · 1350 · landing; then fresh demo banner; GET /api/session.
Look for: "Pusula'ya giriş yap ve kaldığın yerden devam et.", "Google ile açılan alan birkaç gün kalır" vs "Google ile gir: 7 gün kalan yeni bir alan açılır"; `"guest":{"expires":<created+24h>,"ttlDays":7}`.
Evidence: P: s/S1_landing.png, s/S2_after_demo.png. F: 01_landing.png, 17_en_my.png, s5-api output.
Fix: "7 gün" in both places (and align the API); a newcomer subtitle ("Ekibinin işlerini tek panoda izle").

### M38 · Minor · First-time visitor
Source: P C28
Claim: The guest's technical email ("misafir-9a0799d4c286bde97e@misafir.example.test") is shown in the people directory.
Repro: http://localhost:8081/ · 1350 · fresh demo → Ekipler → Kişi rehberi.
Look for: "@misafir.example.test" under "Misafir".
Evidence: P: s/S_Ekipler.png.
Fix: show "Misafir hesabı (e-posta yok)".

### M39 · Minor · Daily user
Source: P C31, F C44
Claim: Creating a task assigned to myself creates an unread notification for me.
Repro: http://localhost:8081/ · 1350 · fresh demo → quick-add "Bildirim testi" + Enter (or Yeni iş "Haftalık vardiya planını yayınla", assignee Misafir) → Bildirimler.
Look for: sidebar "Bildirimler 1"; "Bana gelenler 1 · 1 okunmamış · Bildirim testi" / "… · 1 gelişme · 1 okunmamış".
Evidence: P: misc.py log, s/S_myboard_after_add.png. F: s27 output.
Fix: do not notify the actor of their own action unless "Kendi işlemlerim" is on.

### M40 · Minor · Accessibility user
Source: P C32
Claim: Escape closes the Geri bildirim dialog but focus lands on BODY; other dialogs return focus to their opener.
Repro: http://localhost:8081/ · 1350 · fresh demo → sidebar "Geri bildirim" → Escape → document.activeElement.
Look for: BODY (others: e.g. the "Yeni iş" button).
Evidence: P: dialogs.py log.
Fix: return focus to the "Geri bildirim" button.

### M41 · Minor · Accessibility user
Source: P C33
Claim: In the task drawer an overdue termin is shown only by red colour (`<span class="late">18 Kas 23:59</span>`), while cards say "18 Kas · gecikti".
Repro: http://localhost:8081/ · 1350 · fresh demo → İş listesi → open "ysfdurak.com · Search Console…".
Look for: "Termin … 18 Kas 23:59" without "gecikti".
Evidence: P: s/P_drawer.png, a11y.py log.
Fix: append "· gecikti (27 gün)".

### M42 · Minor · Daily user
Source: P C46
Claim: Overdue rows in Ekip panosu ("18 Kas") carry no "gecikti"; the same task on İş listesi says "18 Kas · gecikti".
Repro: http://localhost:8081/ · 1350 · fresh demo → Ekip panosu vs İş listesi.
Look for: `<span class="focus-date">18 Kas</span>` vs card "18 Kas · gecikti".
Evidence: P: nav.py outerHTML log, s/S3_ekip_panosu.png.
Fix: same "· gecikti" suffix in both places.

### M43 · Minor · Domain expert (Turkish dates)
Source: F C29
Claim: Dates in cards, drawer and history never show a year; overdue items say only "gecikti" without how many days; the header date has no weekday.
Repro: http://localhost:8081/ · 1366×900 · fresh demo → İş listesi / open "Search Console…".
Look for: "18 Kas · gecikti", "Termin 18 Kas 23:59", header "15 Aralık"; the task is 27 days overdue.
Evidence: F: 10_start.png, 13_detail.png.
Fix: "27 gün gecikti"; add year when not current year or > 6 months away; header "15 Aralık 2026, Salı".

### M44 · Minor · Phone user
Source: P C35
Claim: Small touch targets at 390 px: "İşlerde ara" 20×19 px, "Engel / bekleme bildir" 121×22 px on every card, banner "Google ile gir" 78×16 px, "Görüntüle" 56×20 px.
Repro: http://localhost:8081/ · 390×844 · fresh demo → İş listesi; Benim panom.
Look for: those getBoundingClientRect sizes.
Evidence: P: small.py log, evidence/evidence.json end_audit.
Fix: min 24×24 (44×44 preferred) hit area.

### M45 · Minor · Accessibility / Turkish user
Source: P C36
Claim: A Turkish-UI select has an English accessible name: aria-label="Dashboard proje filtresi".
Repro: http://localhost:8081/ · 1350 · fresh demo → Ekip panosu → inspect project select ("Tüm operasyon").
Look for: aria-label "Dashboard proje filtresi".
Evidence: P: filt.py log.
Fix: "Pano proje filtresi".

### M46 · Minor · English user / i18n
Source: P C37, F C36
Claim: In English mode, upper-cased Turkish content uses English case rules: "PORTFÖY YOL HARITASI" instead of "HARİTASI".
Repro: http://localhost:8081/ · 1350 · fresh demo → English → Task list.
Look for: eyebrow "PORTFÖY YOL HARITASI" with `<html lang="en">` (Turkish UI shows "HARİTASI").
Evidence: P: en.json (Task list). F: s13 Task list output.
Fix: `lang="tr"` on user/workspace content, or no CSS `text-transform: uppercase` on it.

### M47 · Minor · Decision-maker
Source: P C39
Claim: A completed task has no completion date, and its creation date changes to "now" on every export.
Repro: http://localhost:8081/ · 1350 · fresh demo → Ayarlar → "Kayıtları indir (JSON)" twice a few minutes apart (or Excel "Tamamlanma").
Look for: "Bütçe Sapma · İşteki Power BI maliyet dashboard'u (6 sayfa)": status done, completedAt missing, createdAt = export time (22:49:11Z then 22:58:25Z in P's runs); Excel Tamamlanma empty.
Evidence: P: dl/tr_pusula-isler.json vs dl/after_revize.json.
Fix: fill seed completedAt/createdAt; never default createdAt to load time.

### M48 · Minor · Admin
Source: P C40
Claim: Settings offers email toggles ("İş güncellemelerini e-postayla al", "Sabah özeti") while the same page says "E-posta bağlantısı: Bağlantı henüz kurulmadı".
Repro: http://localhost:8081/ · 1350 · fresh demo → Ayarlar.
Look for: toggles above "Bağlantı henüz kurulmadı … gerçek e-posta gönderimi için bir gönderim hizmeti bağlanmalı".
Evidence: P: S_Ayarlar, en.json (Settings).
Fix: disable the toggles with "E-posta bağlanınca açılır".

### M49 · Minor · Phone user
Source: P C43
Claim: In Yeni iş at 390 px, "Ana ekip" is cut off ("Genel işler (alan") and the assignment options wrap ("Bir / kişiye", "Birden / fazla / kişiye").
Repro: http://localhost:8081/ · 390×844 · fresh demo → Yeni iş.
Look for: truncated "Genel işler (alan"; wrapped segmented control.
Evidence: P: evidence/shots/step-048.png.
Fix: stack Ana ekip and İş türü vertically below 420 px.

### M50 · Minor · Decision-maker
Source: P C44
Claim: Kararlar is not in date order.
Repro: http://localhost:8081/ · 1350 · fresh demo → Diğer araçlar → Kararlar.
Look for: "16 Kas, 16 Kas, 16 Kas, 16 Kas, 11 Kas, 16 Kas, 15 Kas, 11 Kas, 12 Kas…".
Evidence: P: s/S_Kararlar.png.
Fix: newest first, or group under project headings.

### M51 · Minor · Daily user
Source: P C45
Claim: "Bugün öncelik vereceklerim" on Ekip panosu contains only the 42 overdue tasks and none due today, so it is an overdue list with a "today" title.
Repro: http://localhost:8081/ · 1350 · fresh demo → Ekip panosu.
Look for: "Bugün öncelik vereceklerim 42 iş" = "Geciken 42", "Bugün teslim 0"; dates 18 Kas – 11 Ara.
Evidence: P: s/S3_ekip_panosu.png.
Fix: split into "Geciken (42)" and "Bugün (0)", or title it "Geciken ve bugün".

### M52 · Minor · Manager
Source: F C16
Claim: "Bugün öncelik vereceklerim" on Ekip panosu lists all 42 items with no limit or "daha fazla", making the page about 6,800 px tall.
Repro: http://localhost:8081/ · 1366×900 · fresh demo → Ekip panosu · full-page screenshot.
Look for: "42 iş", 42 rows, page height.
Evidence: F: 04_0_Ekip_panosu.png (1366×6773).
Fix: top 7–10 rows with "Tümünü gör (42)", grouped by team/person.

### M53 · Minor · Team lead
Source: F C18
Claim: The blocker's "Çözüm sorumlusu" is a free-text box, not a member picker.
Repro: http://localhost:8081/ · 1366×900 · fresh demo → open a task → Engel / bekleme bildir → "Engel var…".
Look for: `<input type="text" name="owner" value="Misafir">`.
Evidence: F: s18 AFTER SEL field dump, 33c_after_save.png.
Fix: member select as in Sorumlular; notify the chosen person.

### M54 · Minor · UI designer
Source: F C20
Claim: Reporting a blocker stacks two modals: choosing "Engel var: … →" opens "Engel kaydı" on top of "Engel veya bekleme bildir".
Repro: http://localhost:8081/ · 1366×900 · fresh demo → task → Engel / bekleme bildir → "Engel var…".
Look for: `document.querySelectorAll('[role=dialog]').length === 2`.
Evidence: F: 33c_after_save.png, s19 ("dlgs 2").
Fix: expand the blocker fields inline in the first dialog.

### M55 · Minor · Daily user
Source: F C22
Claim: In Yeni iş the checklist counter stays "0 adım" after three lines are typed; after saving the task shows "Kontrol listesi 0/3".
Repro: http://localhost:8081/ · 1366×900 · fresh demo → Yeni iş → Kontrol listesi ekle → "Adım bir⏎Adım iki⏎Adım üç" (then İşi oluştur as the single save).
Look for: header "0 adım"; detail "Kontrol listesi 0/3".
Evidence: F: s25 ("counter text 0 adım"), 07_dialog_filled.png.
Fix: recount non-empty lines on each input event.

### M56 · Minor · Daily user
Source: F C23
Claim: Başlangıç is filled with the exact current clock time, so a task created at night starts at 01:56.
Repro: http://localhost:8081/ · 1366×900 · fresh demo (after midnight Europe/Istanbul) → create a task (single save) → open it.
Look for: "Başlangıç 15 Ara 01:56".
Evidence: F: s20 DET output; s4 plannedStart "2026-12-15T01:41".
Fix: default to the date only, or the start of the working day (08:00, as the seed uses).

### M57 · Minor · UI designer
Source: F C24
Claim: "İş türü" in Yeni iş has a single option, "Seçilmedi", and is not disabled.
Repro: http://localhost:8081/ · 1366×900 · fresh demo → Yeni iş.
Look for: `[...select.options]` = ["Seçilmedi"].
Evidence: F: s25 output.
Fix: hide until types exist, or link to where types are defined.

### M58 · Minor · Accessibility user
Source: F C25
Claim: The "Ekip havuzuna" assignment option is disabled without explanation when Ana ekip is "Genel işler".
Repro: http://localhost:8081/ · 1366×900 · fresh demo → Yeni iş.
Look for: `disabled=true`, no title, no aria-describedby, greyed out.
Evidence: F: s25 ("havuz btn [True, None, '']"), 05_newtask.png.
Fix: helper text "Ekip havuzu için önce bir ana ekip seç" linked by aria-describedby.

### M59 · Minor · Daily user
Source: F C26
Claim: Escape closes Yeni iş immediately, with no confirmation, even with typed checklist text.
Repro: http://localhost:8081/ · 1366×900 · fresh demo → Yeni iş → Kontrol listesi ekle → 3 lines → Escape.
Look for: `[role=dialog]` count 0.
Evidence: F: s25 ("esc with unsaved draft -> dialog count 0").
Fix: ask "Taslak silinsin mi?" when dirty, or keep the draft as Hızlı iş ekle does.

### M60 · Minor · Daily user
Source: F C27
Claim: With Tekrar "Her gün", Termin still says "isteğe bağlı / Terminsiz de kaydedebilirsin." but saving is rejected with "Tekrarlanan iş için termin tarihi seçin."
Repro: http://localhost:8081/ · 1366×900 · fresh demo → Yeni iş → title → Tekrar "Her gün" → İşi oluştur.
Look for: the quoted texts; POST 400.
Evidence: F: s16 output.
Fix: label "zorunlu" and validate on the client when recurrence is set.

### M61 · Minor · Domain expert
Source: F C28
Claim: The Proje select shows "Günlük operasyon" as default but its value is empty, so the saved task has `project: ""`.
Repro: http://localhost:8081/ · 1366×900 · fresh demo → Yeni iş → Diğer seçenekler → inspect `select[name=project]`; create the task (single save) and check state.
Look for: first option `value="" → "Günlük operasyon"`; created task `"project": ""`.
Evidence: F: s25 project opts, s7 request body.
Fix: make "Günlük operasyon" a real project id or label the empty option "Projesiz".

### M62 · Minor · Daily user (terminology)
Source: F C30
Claim: The due-date field has three names: "Termin" (forms, cards), "HEDEF TARİH" (list view header) and "Bitiş zamanı" (validation error, see M21).
Repro: http://localhost:8081/ · 1366×900 · fresh demo → İş listesi → Toplu işlem (list header); Yeni iş with a past termin (M21).
Look for: "İŞ | SORUMLU | HEDEF TARİH | DURUM"; "Bitiş zamanı başlangıçtan önce olamaz."
Evidence: F: s24 TOPLU output, s6 T1 output.
Fix: "Termin" everywhere.

### M63 · Minor · Technical / SEO
Source: F C32
Claim: The landing page has two different Content-Security-Policy meta tags, and og:url points to localhost.
Repro: http://localhost:8081/ · landing · inspect `<head>`.
Look for: CSP 1 `default-src 'self'; script-src 'self' 'unsafe-inline'…`, CSP 2 `default-src 'none'; script-src 'unsafe-inline'…`; og:url "http://localhost:8081/".
Evidence: F: s1 META output.
Fix: one CSP (preferably an HTTP header); og:url from the public base URL.

### M64 · Minor · Team lead
Source: F C33
Claim: "Üye ekle" role select offers only "Ekip üyesi" and "Görüntüleyici"; a second lead/manager cannot be added.
Repro: http://localhost:8081/ · 1366×900 · fresh demo → Ekipler → Üye ekle.
Look for: `select[name=role]` options "Ekip üyesi — iş alır ve günceller / Görüntüleyici — işleri izler".
Evidence: F: s24 UYE output, 45_uye.png.
Fix: add "Yönetici" / "Ekip lideri" (possibly per team).

### M65 · Minor · Accessibility user
Source: F C35
Claim: No "skip to content" link; 14 Tab presses are needed to get past the sidebar.
Repro: http://localhost:8081/ · 1366×900 · fresh demo → press Tab from page load.
Look for: focus order A pusula → SELECT workspace → … → "Google ile gir" (14th).
Evidence: F: s14 TAB output.
Fix: visually hidden "İçeriğe geç" link to `<main>`.

### M66 · Minor · First-time visitor (English)
Source: F C37
Claim: After switching to English the sample workspace stays Turkish (team, workspace, 36 project names, all tasks).
Repro: http://localhost:8081/ · 1366×900 · fresh demo → English → Team board.
Look for: "Site ve altyapı", "Operasyon ve depo", "Portföy yol haritası", task titles.
Evidence: F: s13 output (62 Turkish lines), 17_en_Team_board.png.
Fix: seed an English sample when the demo is opened in English, or offer a reset on switch.

### M67 · Minor · Manager
Source: F C38
Claim: "Kayıtları indir (JSON)" leaves out comments, members and change history.
Repro: http://localhost:8081/ · 1366×900 · fresh demo → Ayarlar → Kayıtları indir (JSON).
Look for: top-level keys only workspace, exportedAt, teams, workRules, templates, projects, tasks, decisions, blockers, archivedRecent, archived.
Evidence: F: export_pusula-isler.json, s22 output.
Fix: include comments, activity/revision history and members.

### M68 · Minor · Daily user
Source: F C39
Claim: Task title accepts up to 4,000 characters; a 230-character single-word title is saved and fills 4 lines of the agenda row.
Repro: http://localhost:8081/ · 1366×900 · fresh demo → Yeni iş → paste a 230-char title → İşi oluştur (single save) → Benim panom.
Look for: `input[name=title]` maxlength="4000"; row wraps 4 lines.
Evidence: F: 52_long_title_my.png, s27 output.
Fix: ~200-char limit with a counter; steer longer text to İş tarifi.

### M69 · Minor · Daily user
Source: F C40
Claim: "Şablondan" opens an empty template list in the sample workspace.
Repro: http://localhost:8081/ · 1366×900 · fresh demo → Şablondan.
Look for: only "Bir işi aç, üstteki kaydet simgesinden şablona dönüştür…"; JSON `templates: []`.
Evidence: F: 48_sablon.png, s24 SABLON output.
Fix: seed 2–3 templates ("Haftalık sayım", "Yeni personel işe alışma").

### M70 · Minor · Mobile user
Source: F C41
Claim: At 390 px the first screen of Benim panom shows banner, scope card and tabs but no task; Hızlı iş ekle starts near y≈650 of 844.
Repro: http://localhost:8081/ · 390×844 · fresh demo.
Look for: no task row above the bottom nav.
Evidence: F: 20_m_my.png.
Fix: collapse the banner after first view, compact scope chip, move Bugün and Hızlı ekle up.

### M71 · Minor · Daily user
Source: F C42
Claim: Choosing "Bana ata" or another option in a card's assignee select replaces all assignees at once, with no confirmation or undo.
Repro: http://localhost:8081/ · 1366×900 · fresh demo → İş listesi → any card → assignee select (single save).
Look for: `title="Seçim mevcut sorumluların yerini alır"`; options "Bana ata / Tüm ekibe ata (2) / Birkaç kişi seç… / Atamayı kaldır".
Evidence: F: s14 CARD CONTROLS.
Fix: "Geri al" toast after reassignment, or confirm "Yusuf Durak çıkarılsın mı?".

---

## Hypotheses
(Not verified. Merged from P H1–H10 and F's hypothesis list; duplicates combined.)
- Root cause of M1 (P H1, F hyp 1): the first save runs lazy archiving (22 closed tasks leave `tasks`); open blocker e2 points at archived p42 (project karar-odasi), so every later whole-state validation fails. A workspace without blockers on closed tasks may not hit M1. Check the server log for the first save after demo creation.
- (P H2) Every change posts the whole workspace to POST /api/workspace; two people editing at once would overwrite each other. Test with two tabs on the same Google workspace.
- (P H3) Field: should overdue items older than N days require a re-plan (Revize et) instead of staying top of "today"? 42 items in a today list is not actionable.
- (P H4) Field: two blocker concepts ("Engel / bekleme bildir" = waiting reason on a task; "Engel ekle" = blocker record): does "Engelli" count either or both? Ask the owner which one managers should use.
- (P H5) Sample data uses a real person's name and real project backlog ("Yusuf Durak", ysfdurak.com) while the banner says "gerçek kişi ya da şirket bilgisi girme"; owner should decide if intended (related to M14).
- (P H6) New-task hidden field "phase" defaults to "Operasyon" and may be saved as real data unseen (same pattern as M61).
- (P H7) The scope switch "Benim panom / Ekip panosu" was not visible on first load of Benim panom but visible in other loads; check whether it depends on the tab.
- (P H8) Claude/MCP connection, Google workspace, viewer role, recurrence ("Her gün"), checklist "zorunlu" and approval ("requireApproval") flows were not testable because only the first write in a demo succeeds; re-test after M1 is fixed.
- (P H9, F hyp 3) Native validation bubbles ("Please fill out this field.") appeared in English in the Turkish UI (incl. Engel kaydı); probably the headless browser locale, but the app relies on native messages instead of its own text, so UI language and browser language can disagree.
- (P H10) The page never reaches network idle (likely 20 s polling); harmless for users but blocks automated checks.
- (F hyp 2) datetime-local inputs render as "mm/dd/yyyy, --:-- --" in the test browser; probably the browser locale, but native inputs give no control over the Turkish format (gg.aa.yyyy).
- (F hyp 4) Saving "Termini revize et" with an empty Revizyon gerekçesi sends nothing and leaves the dialog open; unclear whether a visible message is shown.
- (F hyp 5) After a failed save the card is not changed optimistically (good); not checked whether a failed task creation always keeps the dialog text.
- (F hyp 6) Workload "Kalan tahmini emek" probably shows 0 because seed tasks have estimatedMinutes 0, which would mislead managers.
- (F hyp 7) "Takip ettiklerim", "Ortak işler" and "7 günlük plan" tabs did not visibly change the top of Ekip panosu; may only change a lower section.
- (F hyp 8) No @mention autocomplete when typing "@Yusuf Durak" in a comment; unknown whether Yusuf would be notified.
