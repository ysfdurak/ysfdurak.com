# Pusula · verdicts (independent verifier, live)

App http://localhost:8081/ · Chromium (Playwright), fresh context per candidate, tr-TR, Europe/Istanbul, 1350×900 / 1366×900 / 390×844 as in each repro. Work and evidence: `/tmp/claude-0/review/pusula/V/` (scripts `*.py`, shots in `s/`, exports `x_*.xlsx`, `j*.json`).
Note: after about 100 demos from 127.0.0.1 the server answered "Bugünlük sınır doldu · Bu bağlantıdan bugün 100 girişsiz demo açıldı." From M47 on, Chromium was started with `--host-resolver-rules=MAP localhost 192.0.2.2`. That is the same server and the same `http://localhost:8081` origin, only from another local source address.

| ID | Verdict | Corrected claim (if Partly) / what you saw | Evidence |
|---|---|---|---|
| M1 | Reproduced | Exact conditions: see "M1 conditions" below | V1: quick-add 1 → 200; quick-add 2 → 400 `{"error":"Engel görevi aynı projede olmalı."}`, text stays in input; after reload "Üçüncü iş" → same 400; 2nd Başlat → 400, card stays "Başlat"; 2nd "Yeniden aç" → 400 (m1.py, post.py, last.py) |
| M2 | Reproduced | | V2: 127.0.0.1 → URL `/demo/misafir`, "İstek reddedildi / Demo isteği başka bir siteden geldi.", 403; localhost works (s/m2.png) |
| M3 | Reproduced | | V3: toast "Ekip üyesi kaydedildi", "2 aktif ekip üyesi", card "Ayşe Yılmaz · Sevkiyat · yusuf@example.test · 49 açık iş", 5 × "Yönetici: Ayşe Yılmaz"; variant → "Yusuf Durak · Bölüm belirtilmedi" (m3.py, s/m3.png) |
| M4 | Reproduced | | V4: status regions at once: ['Engel görevi aynı projede olmalı.', 'İş eklendi; aynı satırdan devam edebilirsin.'] (s/m1_second.png) |
| M5 | Reproduced | | V5: İş listesi 49/108/57 → after Başlat 49/86/37, after completing a task 48/86/38; Ekip panosu "86 toplam iş · Tamamlandı 37 · İptal 0"; ysfdurak.com "7/14 %50"; Arşiv "22 iş"; complete-run "Tamamlanan 1 Son 7 günde" (post.py) |
| M6 | Reproduced | | V6: x_before.xlsx 108 rows (57 Tamamlandı, 2 İptal) → x_after_start.xlsx 86 rows (37 Tamamlandı, 0 İptal) |
| M7 | Reproduced | | V7: Arşiv "0 iş / Henüz arşive taşınmış iş yok."; Excel: 20 Tamamlandı rows with Tamamlanma before now−30 d (27 Eki 15:00 – 13 Kas 20:06) |
| M8 | Partly | After one save, open blocker e2 (Depo Karar Odası) disappears from Engeller (2 cards left). It also disappears from the JSON export (blockers e1, e3 only; p42 in `archived`). The server still validates it (see M1). The "export still has e2 resolved:false" part holds only before the save. | V8: post.py ENGELLER list; j_after.json blockers [e1,e3] (m8.py) |
| M9 | Reproduced | | V9: Engeller 3 × "Çözüm bekliyor"; Depo linked task status "İptal"; Depo card "0/0 iş tamamlandı %0 · 0 Açık · 0 Geciken · 0 Engelli"; Statü panosu chip "Engelli 2"; sum of Engelli over 36 cards = 2 |
| M10 | Reproduced | | V10: "Tüm işler iptal · Depo Karar Odası · 0/0 iş tamamlandı · %0" (proje_ozeti.txt) |
| M11 | Reproduced | | V11: a) after Proje=Pusula, Bağlı iş still has 109 options incl. 15 "ysfdurak.com · …", "Duruş · İlk sürüm (claude.ai)…", "İşbaşı Simülasyonu · 4 haftalık omurga"; save → 400 "Göreve bağlı açık engeli önce çözün.", dialog open. b) from task: Proje defaults to ysfdurak.com but can be changed; Pusula → 400 "Engel görevi aynı projede olmalı.", 2 dialogs stay open (blk.py, blk2.py) |
| M12 | Reproduced | | V12: "Benim panom 0", "Bugün öncelik vereceklerim 0 iş · Bu görünümde iş yok.", KPIs 0/0/0/0; Ekipler "Misafir … 0 açık iş", "Yusuf Durak … 49 açık iş" |
| M13 | Reproduced | | V13: Ekip panosu "Açık iş 49 · Geciken 42 · Bugün teslim 0 · Tamamlanan 0 Son 7 günde", "42 geciken iş var."; rows dated 18 Kas – 11 Ara; calendar only Cum 18 = 5 |
| M14 | Reproduced | | V14: workspace "Portföy yol haritası", tasks "ysfdurak.com · LinkedIn tanıtım gönderisi", "Fikir · Muhtar (komedi oyunu)"; Kararlar contains "Mülakatta en çok sorgulanacak yer" and "kodu Claude ile yazdım" |
| M15 | Reproduced | | V15: Rampa Krizi task "Yapılacak iş" shows "Tarih yaklaşıktır: konuşma notlarındaki güne göre."; JSON p1 description has both sentences |
| M16 | Not reproduced | On Benim panom the opened "Dağılım ve teslim takvimi" shows "0 toplam iş" and all zeros. Clicking the tab Ekip havuzu / Ortak işler / Takip ettiklerim switches to Ekip panosu ("Ekibin bir bakışta.", Açık iş 49), where 108 is the correct team scope | V16: ep3.py, ep4.py, s/m16_benim.png |
| M17 | Reproduced | | V17: Son 30 gün: "İlk termine göre 36/36 · Güncel termine göre 36/36" with "Geciken 42" |
| M18 | Reproduced | | V18: "Fikir havuzu · Beyin fırtınasından kalan ve sırası gelmemiş fikirler. · 0/8 iş tamamlandı %0 · 8 Açık · 8 Geciken", status "Gecikme var"; header "25 müdahale gerekiyor" |
| M19 | Reproduced | | V19: 42 × `<button class="text-button">Engel / bekleme</button>` in Ekip panosu rows, LinkedIn row (open blocker e1) identical to the others; card `<button class="text-button card-wait-action">Engel / bekleme bildir</button>`; drawer buttons "Engel / bekleme bildir" and "Engel bildir" |
| M20 | Reproduced | | V20: Mevcut termin "18 Kas 23:59" → after "Yarın" "16 Ara 23:59", unsaved (s/m20.png) |
| M21 | Reproduced | | V21: Termin 2020-01-01 10:00 → 400 "Bitiş zamanı başlangıçtan önce olamaz.", dialog stays; plannedStart default = now, inside "Diğer seçenekler" |
| M22 | Reproduced | | V22: estimatedMinutes has no min/max; "-30" stays, checkValidity() true → 400 "İstek işlenemedi."; "99999999" → same 400 |
| M23 | Reproduced | | V23: column O "Bekleme / engel notu" empty on all 108 rows (seed) and on "Vaka notlarını tamamla" after adding blocker while its card shows "! 1 engel / ön koşul · Müşteri onayı bekleniyor (Ahmet Bey)"; Gecikti: 42 "Evet", 66 blank, no "Hayır" (x_blocker.xlsx) |
| M24 | Reproduced | | V24: "isbasi"/"ISBASI" → "Eşleşen iş yok."; "işbaşı" → 2 tasks + project (s/m24.png) |
| M25 | Reproduced | | V25: English Settings: "Arşiv … Kapanan işleri arşive taşı · 7 gün sonra · 30 gün sonra · 90 gün sonra … Arşivi aç" |
| M26 | Reproduced | | V26: on Ekipler → English → "My agenda for today.", active "My board" |
| M27 | Reproduced | | V27: 390 px menu: Projeler, Kararlar, Engeller, Arşiv, Ayarlar, Çalışma alanı ekle; Ayarlar has neither English nor Oturumu kapat (s/phone_menu.png) |
| M28 | Reproduced | | V28: 5 × "2 aktif kişi · Yönetici: Yusuf Durak"; directory Misafir "Yönetici", Yusuf Durak "Ekip üyesi" |
| M29 | Reproduced | | V29: "Ekip tanımı kaydedildi", two cards "Öğrenme" |
| M30 | Partly | Row buttons have no task in their name: AX tree has 42 × "Engel / bekleme", 39 × "Başlat" and 3 "Tamamla" (not 42 × Başlat); "Revize et" on cards has aria-label "… terminini revize et" | V30: `<button class="button small-button">Başlat</button>` in `.focus-queue-end`; CDP AX counts |
| M31 | Reproduced | | V31: "8/15 tasks completed · %53" |
| M32 | Reproduced | | V32: TR card shows goal sentence and "Proje hedefi belirlenmedi"; EN "No project target date" |
| M33 | Reproduced | | V33: "36 proje · 25 müdahale gerekiyor · 5 tamamlandı", 36 × "Proje hedefi belirlenmedi" |
| M34 | Reproduced | | V34: URL "http://localhost:8081/" before and after reload on Ekipler; after reload "Bugün benim gündemim." |
| M35 | Reproduced | | V35: all three texts present (Ekipler bottom, Kullanım rehberi, Üye ekle dialog) |
| M36 | Reproduced | | V36: "Rampa çizelgeleme optimizasyonu yapılmayacak · … · Etkisi: · Düzenle" |
| M37 | Reproduced | | V37: landing "kaldığın yerden devam et", "Google ile açılan alan birkaç gün kalır"; banner "7 gün kalan"; /api/session guest `expires` 2026-12-16 00:28 UTC (created ~00:28 → +24 h), `ttlDays: 7` |
| M38 | Reproduced | | V38: "misafir-…@misafir.example.test" under Misafir |
| M39 | Reproduced | | V39: quick-add "Bildirim testi" → Bildirimler "Bana gelenler 1 · 1 okunmamış · Bildirim testi · 1 gelişme · 1 okunmamış" |
| M40 | Reproduced | | V40: after Escape on Geri bildirim activeElement = BODY; Yeni iş + Escape → BUTTON "Yeni iş" |
| M41 | Reproduced | | V41: drawer `<span class="late">…18 Kas 23:59</span>`, no "gecikti" |
| M42 | Reproduced | | V42: Ekip panosu `<span class="focus-date">…18 Kas</span>` vs card "18 Kas · gecikti" |
| M43 | Reproduced | | V43: "18 Kas · gecikti", "Termin 18 Kas 23:59", header "15 Aralık" (no year, no weekday, no day count) |
| M44 | Reproduced | | V44: 390 px: İşlerde ara 20×19, card-wait-action 121×22, Google ile gir 78×16, Görüntüle 56×20 |
| M45 | Reproduced | | V45: select aria-label "Dashboard proje filtresi" (shows "Tüm operasyon") |
| M46 | Reproduced | | V46: lang="en", eyebrow "PORTFÖY YOL HARITASI" |
| M47 | Partly | Seed "Bütçe Sapma · İşteki Power BI…" is done with empty completedAt/closedAt and empty Excel Tamamlanma. createdAt equals the session load time (00:20:22Z) but stayed the same across two exports 65 s apart in one session, so it does not change "on every export" | V47: j1.json / j2.json |
| M48 | Reproduced | | V48: toggles "İş güncellemelerini e-postayla al", "Sabah özeti" above "E-posta bağlantısı · Bağlantı henüz kurulmadı" |
| M49 | Reproduced | | V49: 390 px "Genel işler (alan" truncated; "Bir / kişiye", "Birden / fazla / kişiye" wrapped (s/phone_newtask.png) |
| M50 | Reproduced | | V50: dates "16 Kas, 16 Kas, 16 Kas, 16 Kas, 11 Kas, 16 Kas, 15 Kas, 11 Kas, 12 Kas, …" |
| M51 | Reproduced | | V51: "Bugün öncelik vereceklerim 42 iş" = Geciken 42, Bugün teslim 0, dates 18 Kas – 11 Ara |
| M52 | Reproduced | | V52: 42 rows in `.focus-queue-list`, no "daha fazla"/"Tümünü gör", scrollHeight 6773 at 1350×900 |
| M53 | Reproduced | | V53: `<input maxlength="4000" type="text" value="Misafir" name="owner">` |
| M54 | Reproduced | | V54: after "Engel var…" `[role=dialog]` count 2 |
| M55 | Reproduced | | V55: summary stays "0 adım" after 3 lines; detail "Kontrol listesi 0/3" |
| M56 | Reproduced | | V56: plannedStart default "2026-12-15T03:21" (local clock); detail "Başlangıç 15 Ara 03:24" |
| M57 | Reproduced | | V57: options ["Seçilmedi"], disabled=false |
| M58 | Reproduced | | V58: Ekip havuzuna disabled=true, title "", no aria-describedby |
| M59 | Reproduced | | V59: 3 checklist lines + Escape → dialog count 0 |
| M60 | Reproduced | | V60: with "Her gün", "isteğe bağlı" and "Terminsiz de kaydedebilirsin." still shown; save → 400 "Tekrarlanan iş için termin tarihi seçin." |
| M61 | Reproduced | | V61: first option value "" "Günlük operasyon"; saved task `"project": ""` |
| M62 | Reproduced | | V62: Toplu işlem header "İŞ \| SORUMLU \| HEDEF TARİH \| DURUM"; M21 error "Bitiş zamanı …" |
| M63 | Reproduced | | V63: two CSP metas ("default-src 'self'; script-src 'self' 'unsafe-inline'…", "default-src 'none'; script-src 'unsafe-inline'…"), og:url "http://localhost:8081/" |
| M64 | Reproduced | | V64: role options "Ekip üyesi — iş alır ve günceller", "Görüntüleyici — işleri izler" |
| M65 | Reproduced | | V65: no skip link; 14th Tab = A "Google ile gir" |
| M66 | Reproduced | | V66: English Team board shows "Site ve altyapı", "Operasyon ve depo", "Portföy yol haritası", "LinkedIn tanıtım…" |
| M67 | Reproduced | | V67: keys workspace, exportedAt, teams, workRules, templates, projects, tasks, decisions, blockers, archivedRecent, archived |
| M68 | Partly | maxlength="4000" confirmed; a 230-character one-word title saves and wraps to 3 lines (not 4) in the Benim panom row at 1366 px | V68: s/m68.png |
| M69 | Reproduced | | V69: Şablondan shows only the hint "Bir işi aç, üstteki kaydet simgesinden şablona dönüştür…"; stateDelta `templates: []` |
| M70 | Reproduced | | V70: 390×844 first screen has no task row; Hızlı iş ekle input at y=633 (s/phone_my.png) |
| M71 | Reproduced | | V71: `title="Seçim mevcut sorumluların yerini alır"`; options Bana ata / Tüm ekibe ata (2) / Birkaç kişi seç… / Atamayı kaldır |

## M1 conditions (for the fix)
- Trigger: in a fresh demo the first successful write (any kind: quick-add, Yeni iş, Başlat, member, blocker edit) returns 200 and archives 22 closed tasks (`removed: [p1, p16, p37, p39, p42, …, p99]`). One of them is p42, the cancelled task in project karar-odasi. Seed blocker e2 (`project: karar-odasi, task: p42`) stays on the server, but the client's blocker list loses it (stateDelta blockers = e1, e3).
- From then on, every write fails: 2nd quick-add, Başlat, "Yeniden aç", and editing another blocker. Each gets 400 `{"error":"Engel görevi aynı projede olmalı."}`, although the patch holds only the edited record (`project:"", depends:[]`). A reload does not help, and the error persists across revisions.
- Marking e2 "Engel çözüldü" as the first save does **not** help: later saves still fail, so resolved blockers are still validated. Clearing e2's "Bağlı iş" as the first save **does** help: every later save returns 200, also after reload (revision 2, 3, 4).

## Seen while verifying (not counted)
- Demo rate limit: "Bugünlük sınır doldu · Bu bağlantıdan bugün 100 girişsiz demo açıldı." after about 100 demos from one address. Automated reviews share this budget.
- The second "Yeniden aç" shows both "Engel görevi aynı projede olmalı." and the success toast "Durum güncellendi", so M4's pattern also applies to status changes.
- On Benim panom the tabs Ekip havuzu / Ortak işler / Takip ettiklerim silently switch the page to Ekip panosu.
- A task created via Yeni iş without a termin raises "Benim panom 1" but does not appear in the Benim panom "Bugün öncelik vereceklerim" list (0 iş).

71 candidates · 66 reproduced · 4 partly · 1 not reproduced · 0 not testable
