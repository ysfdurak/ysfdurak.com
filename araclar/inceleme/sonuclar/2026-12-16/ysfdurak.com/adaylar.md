# Merged candidates · ysfdurak.com (local copy) · http://localhost:8104

Viewport 1280x1000, light theme, unless the repro says otherwise. Sample dates in the tools are offsets from the system date (15 December 2026, a Tuesday).
Downloadable files are unmodified copies of what the site serves; the URL and the local path are the same file.
Where the two reviewers gave different severities, the higher one is shown.

### M1 · [Blocker] · Daily user
Claim: The Turkish calculators read a number typed with the Turkish thousands separator as a decimal, with no warning: in the takt calculator a demand of "1.800" (the way the page itself writes it) becomes 1.8 and the takt comes out 1,000 times too long. The line-balance and standard-time calculators do the same with "1.200" seconds.
Repro: (a) http://localhost:8104/tr/rehber/takt-zamani-nedir/ · keep the defaults (8 hours, 60 min) · replace 1800 with `1.800` in "Vardiyadaki talep (adet)" · read the result; repeat with `1800`. (b) http://localhost:8104/tr/rehber/hat-dengeleme-yamazumi/ · station loads `1.200 1.350`, takt `1.400`. (c) http://localhost:8104/tr/rehber/zaman-etudu-nasil-yapilir/ · observations `1.250 1.300 1.275`.
Look for: (a) "Takt = 14.000 sn / adet", "Saatte 0 adet çıkmalı", "Gereken kişi 0,0 → 1"; with `1800` it is "14,0 sn", 257, "3,6 → 4". The page text says "1.800 koli" and the same box prints "25.200 sn". (b) "Darboğaz istasyon 2, 1,4 sn", "Saatlik çıktı 2.667". (c) "Ortalama 1,28 sn".
Fix: In all Turkish calculators treat `^\d{1,3}(\.\d{3})+$` as thousands, or reject it with "binlik ayırıcı kullanma"; require whole units for demand; echo the parsed values.
Source: P C1, F C1, F C2

### M2 · [Blocker] · Daily user
Claim: "Örneği yükle / Örneği doldur" erases what the user has typed, with no confirmation and no undo, in all four worksheet tools (FMEA, 5 Neden, 8D, meeting minutes), although the clear buttons do ask.
Repro: http://localhost:8104/tr/rehber/8d-nedir/ · type `Benim konum` in "8D konusu" and some text in D1 · click "Örneği doldur". Same on http://localhost:8104/tr/rehber/fmea-nedir/ (add an own row, then "Örneği yükle"), http://localhost:8104/tr/rehber/5-neden-balik-kilcigi/ and http://localhost:8104/tr/rehber/toplanti-tutanagi-nasil-yazilir/. Log dialog events.
Look for: Own text or row is gone; "8D konusu" holds "Cam ve seramikte hasarlı koli şikâyeti"; no dialog fires. "Temizle" on 8D and 5 Neden asks "Form temizlensin mi?"; "Tabloyu temizle" on FMEA asks "Tablodaki tüm satırlar silinsin mi?".
Fix: Ask the same confirmation when the form is not empty, or offer "Geri al" after loading.
Source: P C3, F C3

### M3 · [Major] · Daily user
Claim: The English line-balance calculator silently splits decimal-comma loads into extra stations: "13,5 12,5 14 8" (4 stations) becomes 6 stations with a different efficiency.
Repro: http://localhost:8104/en/guides/yamazumi-line-balancing/ · type `13,5 12,5 14 8` in "Station loads", takt 14; repeat with `13.5 12.5 14 8`.
Look for: With commas: "Balance efficiency = 68%", bottleneck "station 5", "Minimum stations 5". With dots: 86%, station 3, 4. The hint says only "Separate with spaces or new lines".
Fix: Reject commas without a following space (as the other English calculators do), or echo "6 stations read".
Source: P C2 only

### M4 · [Major] · Daily user
Claim: The WBGT calculator blocks the indoor result when the dry-bulb field is empty, although the field says it is used only in direct sun.
Repro: http://localhost:8104/en/guides/wbgt-heat-stress/ · leave Environment on "Indoors or in the shade" · clear "Dry-bulb, shaded (°C)". Also http://localhost:8104/tr/rehber/isi-stresi-wbgt/ · Ortam "İç ortam ya da gölge" · clear "Kuru termometre".
Look for: The result is replaced by "Dry-bulb, shaded (°C): enter a number between -20 and 60." / "Kuru termometre (°C): -20 ile 60 arasında bir sayı gir."; hint under the field "Only used in direct sun" / "Yalnız güneş altında kullanılır". Indoor formula on the page: 0.7 × tnw + 0.3 × tg.
Fix: Validate the field only when direct sun is selected; disable or hide it otherwise.
Source: P C4, F C6

### M5 · [Major] · Daily user
Claim: The REBA and NIOSH Excel forms stay blank with no message if any yellow cell is empty; in REBA the "0 hayır / no" rows must be typed too, and the sheet does not say so.
Repro: Download http://localhost:8104/dosya/reba-formu.xlsx (<calisma>/site/F/dosya/reba-formu.xlsx) · sheet "REBA formu" · fill column C (C6:C24) with the example values but leave the zero answers empty · recalculate · read C25:C31. Same in http://localhost:8104/dosya/reba-worksheet.xlsx (<calisma>/site/F/dosya/reba-worksheet.xlsx) with 18 of 19 cells filled ("Shoulder raised" empty), and in http://localhost:8104/dosya/niosh-worksheet.xlsx (<calisma>/site/F/dosya/niosh-worksheet.xlsx). Work on a copy.
Look for: C25:C31 empty; formula `IF(COUNT(C6:C24)<19,"",…`; NIOSH uses `COUNT(C6:C13)<8`. Row 2 only says "Type the scores in the yellow cells".
Fix: Pre-fill yes/no rows with 0 or treat blanks as 0, or show "n hücre boş / n cells missing".
Source: P C49, F C14

### M6 · [Major] · Daily user
Claim: All five downloadable Excel files contain formulas without stored results, so the example sheets show empty result cells in viewers that do not recalculate.
Repro: Read without recalculating (openpyxl `data_only=True`): http://localhost:8104/dosya/niosh-formu.xlsx (<calisma>/site/F/dosya/niosh-formu.xlsx) sheet "Örnek" C20; http://localhost:8104/dosya/niosh-worksheet.xlsx (<calisma>/site/F/dosya/niosh-worksheet.xlsx) sheet "Example" C20, C21, C22, D21; the example sheets of <calisma>/site/F/dosya/reba-formu.xlsx and <calisma>/site/F/dosya/reba-worksheet.xlsx C30, C31, D30; <calisma>/site/F/dosya/fine-kinney-tablosu.xlsx H5, I5, P5.
Look for: None / empty `<v>` for the formula cells.
Fix: Recalculate and save the files with cached values before publishing.
Source: P C50, F C13

### M7 · [Major] · Daily user
Claim: Typing "niosh" in the search box of the Turkish Guides page shows 0 guides although the NIOSH guide is on that page, and the Turkish Roadmap search returns 0 records for "power bi", "nabiz", "sirdas", "kiyas" and "VIDEO" although matching projects are listed: both page filters depend on letter case and Turkish letters.
Repro: (a) http://localhost:8104/tr/rehber/ · "Rehberlerde ara": type `niosh`, then `NIOSH`; also `ishikawa`/`Ishikawa`, `fine`/`FINE`, `pivot`/`PIVOT`, `gurultu`. (b) http://localhost:8104/tr/rota/ · "Rota içinde ara": type `power bi`, `nabiz`, `sirdas`, `kiyas`, `VIDEO`, then `nabız`, `Kıyas`.
Look for: (a) "0 rehber gösteriliyor" for niosh, "1 rehber gösteriliyor" for NIOSH (and nıosh); ishikawa 0 / Ishikawa 1; fine 1 / FINE 0; pivot 1 / PIVOT 0; gurultu 0. (b) "0 kayıt gösteriliyor" for the first five; nabız 1, Kıyas 1; the Measure Sieve card contains "Power BI". The header search (key /) finds NIOSH for `niosh`.
Fix: Normalise i/ı/İ/I and diacritics on both sides, reusing the header search's matching.
Source: F C4, F C5 only

### M8 · [Major] · Field expert
Claim: The standard-work example has the operator print and stick the pallet label while the machine is wrapping that pallet, against the page's own safety rule, and neither version has a step for removing the wrapped pallet.
Repro: http://localhost:8104/tr/rehber/standart-is-kombinasyon-tablosu/ · table "Yeni düzen", the current-state table, and "Sık yapılan hatalar".
Look for: "Streç sarma · Makine · 15–60" and "Etiket yazdırma ve yapıştırma · El işi · 15–35"; "Makine çalışırken yapılacak iş, operatörü makinenin tehlikeli alanına sokmamalıdır."; steps are bring pallet, start, wrap, label, prepare next; in the current state the label comes after wrapping (60–80). The page builds a 60 s cycle and "60 palet/saat" on this.
Fix: Only print the label during wrapping and stick it after 60 s (or say it goes on the previous pallet), add the removal step, recompute the cycle.
Source: P C21, F C34

### M9 · [Major] · Field expert
Claim: The time-study guide's caption under the app screenshot gives another allowance formula than the guide, the tool's method page and the screenshot itself.
Repro: http://localhost:8104/tr/rehber/zaman-etudu-nasil-yapilir/ · section 5 formula, then the step-table image of Video İş Etüdü (including its "Toplama" row) and its caption. Compare http://localhost:8104/en/projects/video-zaman-etudu/method-and-privacy/.
Look for: Guide "Standart süre = Normal süre ÷ (1 − Tolerans)"; caption "normal × (1 + tolerans) = standart süre". Image: Normal 2,200 → Standart 2,588; "Toplama" normal 5,867 → standard 6,902 (allowance 15%). Method page: "Normal ÷ (1 − allowance ÷ 100)".
Fix: Caption: "normal ÷ (1 − tolerans) = standart süre".
Source: P C11, F C19

### M10 · [Major] · Field expert
Claim: The Turkish REBA guide's app screenshots use other inputs than the guide although a caption says they show the same steps: the job scores 8 → 4 in the images, 10 → 5 in the guide's table, and the same photo and scenario is 10 → 6 on the instructors page.
Repro: http://localhost:8104/tr/rehber/reba-nasil-hesaplanir/ · "REBA skoru = 9 + 1 = 10", the "Önce / Sonra" table, the app screenshots and their captions; then http://localhost:8104/tr/egitmenler/ exercise 1 and http://localhost:8104/en/guides/reba-assessment/.
Look for: Caption "bu rehberdeki adımların aynısını gösterir: Grup A, Grup B, Tablo C ve aktivite puanı" over an image with trunk 4, neck 1, "kavrama 0", "aktivite 0 = REBA 8"; caption "Aynı iş palet yükseltici ile … gövde 20°, diz 10° olunca REBA 8'den 4'e iner"; table "10 · Yüksek / 5 · Orta"; instructors page "REBA 10, senaryoda 6"; the English guide shows 10.
Fix: Retake the Turkish screenshots with the guide's inputs (fair coupling, activity), or state the different inputs.
Source: P C12, P C13, F C31

### M11 · [Major] · Field expert
Claim: The NIOSH guide says raising the pallet improves the three lowest multipliers HM, FM and VM at once, but the list below it shows VM, HM, DM and AM, and FM does not change.
Repro: http://localhost:8104/tr/rehber/niosh-kaldirma-denklemi/ "Hangi çarpanı düzeltmeli?" and http://localhost:8104/en/guides/niosh-lifting-equation/ "Which multiplier to fix first".
Look for: "en düşük değerler HM (0,63), FM (0,72) ve VM (0,82). Paletin yükseltici üzerine konması üçünü birden etkiler" / "improves three of them at once:"; bullets VM, HM, DM, AM; FM in the new result.
Fix: "Improves VM, HM, DM and AM; FM stays 0.72" in both languages.
Source: P C22, F C25

### M12 · [Major] · Field expert
Claim: Neither the NIOSH guides nor the calculator mention the recovery time that the ≤1 h and 1–2 h duration classes require, so a user can pick a favourable frequency multiplier for an all-day job with short breaks.
Repro: http://localhost:8104/en/guides/niosh-lifting-equation/ · search the page for "recovery" · open "Total duration". http://localhost:8104/tr/rehber/niosh-kaldirma-denklemi/ · search "toparlanma", "dinlenme".
Look for: No match; options only "Up to 1 hour / 1–2 hours / 2–8 hours" and "total duration". At 4 lifts/min the calculator's FM is 0.84 (up to 1 h) vs 0.45 (2–8 h).
Fix: Add one line under Total duration and in the guide on the recovery period needed for the shorter classes.
Source: F C27 only

### M13 · [Major] · Field expert
Claim: The FMEA example's detection scores do not follow the detection scale on the same page, and the same control is scored differently in two rows.
Repro: http://localhost:8104/tr/rehber/fmea-nedir/ · open the "Saptanabilirlik (S)" list and compare with the table "Depo örneği: sipariş toplama" and the after-action table.
Look for: "Paketlemede gözle kontrol" is 6 in row 1 and 4 in row 3 (RPN 80, "Düşük"); "Paketlemede tartım yok (7)"; "Paketlemeci fark ediyor (2)"; mandatory barcode scan 2; new weighing control "6 · 3 · 3". Scale: 1 = Sistem kesin engeller (ör. zorunlu barkod), 2 = Otomatik kontrol hemen yakalar, 4 = Her üründe ölçüm (ör. tartım), 5 = Her üründe gözle kontrol, 6 = Gözle kontrol, yoğunlukta atlanabilir, 7 = Rastgele örnekleme, 8 = Yalnız müşteri bildirirse, 10 = Kontrol yok.
Fix: Re-score the example (and the tool's sample) from the scale, identical controls identically, and recompute the RPNs.
Source: P C19, F C32, F C33

### M14 · [Major] · Field expert
Claim: The FMEA calculator assigns priority with RPN limits that are stated nowhere (low below 100, medium from 100, high from 200), while the page says there is no universal threshold.
Repro: http://localhost:8104/tr/rehber/fmea-nedir/ · choose Ş/O/S 5/4/4 (80), 5/5/4 (100), 2/10/10 (200) · read the result and the FAQ.
Look for: "Düşük öncelik", "Orta öncelik", "Yüksek öncelik"; FAQ "Evrensel bir eşik yoktur. Kurumlar kendi eşiklerini koyar"; CSV column "Öncelik".
Fix: Show "Bu araçta: 200+ yüksek, 100–199 orta" beside the result, or let the user set the limits.
Source: P C20 only

### M15 · [Major] · Daily user
Claim: The FMEA tool tells the user to set an action, owner and date, but its form, table, print and CSV have no field for action, owner, due date or new scores.
Repro: http://localhost:8104/tr/rehber/fmea-nedir/ · "Örneği yükle" · "Excel'e indir (CSV)" and "Yazdır".
Look for: "Yüksek öncelik: önlem, sorumlu ve tarih belirleyin."; CSV header "Süreç adımı;Hata türü;Etki;Ş;Neden;O;Mevcut kontrol;S;RPN;Öncelik". The guide's step 7 and second table use Önlem, Sorumlu, Yeni Ş·O·S, Yeni RPN.
Fix: Add action, owner, due date and after-action S/O/D/RPN columns, at least to export and print.
Source: F C8 only

### M16 · [Major] · Field expert
Claim: In the OEE guide the text after the Pareto figure describes other data than the figure: the figure's first item is hydraulic leak, the text ranks battery/charging first.
Repro: http://localhost:8104/tr/rehber/makine-durus-analizi-oee/ · "4. adım: Pareto ile önceliği bulmak" · Pareto image and the list after it.
Look for: Image: "RT-HID Hidrolik kaçak 13,2 sa · kümülatif %42", "SR-TRY Tray / klape" 3,2 sa, FL-HID 2,8 sa, KV-BNT 2,6 sa, no battery row visible; text "Bu örnekte iyileştirme sırası açıktır": "Akü / şarj (310 dk)", "Hidrolik kaçak (240 dk)", "Lastik hasarı (150 dk)".
Fix: Rewrite the list from the chart, or restore the original table.
Source: P C14, F C22

### M17 · [Major] · Field expert
Claim: The OEE guide says minor stops lower Performance, then subtracts recorded minor stops from Availability in its worked example.
Repro: http://localhost:8104/tr/rehber/makine-durus-analizi-oee/ · table "6 büyük kayıp" and table "Örnek: reach truck, bir vardiya".
Look for: "Küçük duruşlar … Performans" vs "Duruşlar: arıza 40 + akü değişimi 20 + kayıtlı küçük duruş 10 = 70 dk" and "Kullanılabilirlik = 380 ÷ 450 = %84,4".
Fix: Move the 10 minutes to performance, or state the rule for recorded minor stops.
Source: P C17, F C21

### M18 · [Major] · First-time reader
Claim: The OEE guide discusses a waterfall chart ("Şelale") and a 60-minute speed loss "in this example", but no waterfall is on the page; the image above shows another data set.
Repro: http://localhost:8104/tr/rehber/makine-durus-analizi-oee/ · paragraph after the Nabız OEE screenshot; list the page's images.
Look for: "Şelale, tek bir OEE sayısından daha çok şey söyler. Bu örnekte hız kaybı (60 dk) neredeyse duruş kadar büyük."; image shows OEE %77,7, availability %99,7; images are nabiz-kayip, nabiz-alti-kayip, nabiz-oee, nabiz-pareto.
Fix: Add the waterfall (450 → 380 → 320 → 312 min) before the paragraph.
Source: P C16, F C24

### M19 · [Major] · Field expert
Claim: The MTBF guide says calendar time must not be used as the time base, but its own app screenshot shows MTBF on that base.
Repro: http://localhost:8104/tr/rehber/mtbf-mttr-hesaplama/ · "Hangi zaman tabanı" and the Arıza Defteri screenshot.
Look for: "Takvim süresi: 30 gün × 24 saat … Kullanılmamalı."; image title "Ekipman · son 30 gün", rows with 1 failure: MTBF 715, 715, 717, 716 sa; 2 failures: 355 sa.
Fix: Compute with planned time and retake the screenshot, or say in the caption that the equipment is planned 24/7 / that calendar time is used.
Source: P C18, F C20

### M20 · [Major] · First-time reader
Claim: The MTTR section announces a breakdown of a 95-minute repair and then shows none.
Repro: http://localhost:8104/tr/rehber/mtbf-mttr-hesaplama/ · section "MTTR'yi parçalarına ayırmak".
Look for: "…ortalama 95 dakikalık bir onarım şöyle dağılabilir:" directly followed by "Her parça farklı bir iyileştirmeye götürür:"; the table has only "Parça / Nasıl kısalır", no minutes.
Fix: Add the minutes per part (summing to 95), or delete the sentence.
Source: P C15, F C23

### M21 · [Major] · Field expert
Claim: The English REBA guide and calculator give almost the same action for medium and high risk.
Repro: http://localhost:8104/en/guides/reba-assessment/ · table under "Step 4"; calculator with inputs that give REBA 5 and REBA 8. Compare http://localhost:8104/tr/rehber/reba-nasil-hesaplanir/.
Look for: 4–7 Medium "Investigate, change soon"; 8–10 High "Investigate and change soon". Turkish: "İnceleme ve önlem gerekli" / "Kısa sürede inceleme ve değişiklik gerekli".
Fix: Medium: "Investigate; change needed". High: "Investigate and change soon".
Source: P C38, F C30

### M22 · [Major] · Privacy-minded visitor
Claim: Video Work Study privacy statements conflict: the method page says the app can connect only to its own address, the privacy policy says usage measurement to olcum.ysfdurak.com is on in that app's browser version.
Repro: http://localhost:8104/en/projects/video-zaman-etudu/method-and-privacy/ "Browser lock" and "Watch the Network tab"; then http://localhost:8104/en/privacy/ section 3. Same in Turkish.
Look for: "blocks every connection except to the app's own address", "Only the app's own files appear" vs "It is currently on … in the … Video Work Study (browser)".
Fix: Say on the method page that anonymous usage counts go to olcum.ysfdurak.com and never contain the video.
Source: P C10 only

### M23 · [Major] · Privacy-minded visitor
Claim: Two deletion times are given for the Pusula demo space: 7 days in the summaries, 24 hours for the no-sign-in trial.
Repro: http://localhost:8104/en/privacy/ · table row Pusula, then section 4 "Trying without sign-in"; then http://localhost:8104/en/projects/pusula/ header note and demo steps.
Look for: Privacy summary "After 7 days"; section 4 "deleted with everything in it after 24 hours"; project page header "deleted entirely after 7 days", demo steps "deleted after 24 hours".
Fix: "24 hours without sign-in, 7 days with Google sign-in" in the summary and the header.
Source: P C30, F C47

### M24 · [Major] · Privacy-minded visitor
Claim: The privacy policy's lists of measured and unmeasured apps leave out Kesit, Kıyas, Query Map, Synthetic Data Workshop and Incentive Lab.
Repro: http://localhost:8104/tr/gizlilik/ and http://localhost:8104/en/privacy/ · section 3; search the five names.
Look for: "Şu an bu sitede … açıktır" and "Sırdaş, Duruş, Measure Sieve ve ShiftFlow'da ölçüm bilerek yoktur"; the five names appear only in the table at the top.
Fix: Put each app in one of the two lists.
Source: P C29 only

### M25 · [Major] · Decision-maker
Claim: "How I work" says Emanet is in pilot and will join the site later, but Emanet is listed as a live project with its own page.
Repro: http://localhost:8104/en/how-i-work/ "Not done yet" and http://localhost:8104/tr/nasil-calisiyorum/ "Henüz yapılmayanlar"; then http://localhost:8104/en/projects/ and http://localhost:8104/tr/rota/ stage "Canlı".
Look for: "Zimmet, Kalkan, Nabız and Emanet above are in pilot and will join the site afterwards" / "Yukarıdaki Zimmet, Kalkan, Nabız ve Emanet pilot aşamasında, siteye pilottan sonra gelecek"; Emanet under Operations and Warehouse (5), "Canlı / Live" on the roadmap.
Fix: Remove Emanet from the sentence.
Source: P C7, F C45

### M26 · [Major] · Decision-maker
Claim: "How I work" first says every server app is pushed to 1,000 users, then says only Pusula was measured.
Repro: http://localhost:8104/en/how-i-work/ (also http://localhost:8104/tr/nasil-calisiyorum/) · "Realistic load, then 1,000 users" (block 3) and "Not done yet"; then the project pages of Destek Merkezi, Diyalog, Emanet, İvme, Aday Atölyesi and Deadline Odds.
Look for: "Then I push every server app to 1,000 users" vs "only Pusula has been measured with 1,000 users"; "load test: not done yet" on the project pages.
Fix: Phrase the first paragraph as the plan and name what has been tested.
Source: P C9, F C44

### M27 · [Major] · Decision-maker
Claim: "How I work" reports an Emanet run with 1,000 users, while the Emanet project page says its load test has not been done.
Repro: http://localhost:8104/tr/nasil-calisiyorum/ card "Emanet 1000 kişide çöktü…" and the sentence "yalnız Pusula 1000 kişiyle ölçüldü"; then http://localhost:8104/tr/projeler/emanet/ "Nasıl doğrulandı". Same in English.
Look for: "SONRA 0,05 sn, hata yok" vs "yük testi: henüz yapılmadı" ("load test: not done yet").
Fix: Update the Emanet badge and the "yalnız Pusula" sentence.
Source: P C8 only

### M28 · [Major] · Decision-maker
Claim: The Measure Sieve test count differs: home says 22 tests run on every push, the project page says 43.
Repro: http://localhost:8104/en/ "Open evidence from three projects" → Measure Sieve card; then http://localhost:8104/en/projects/measure-sieve/. Turkish: http://localhost:8104/tr/ "Üç projede açık kanıt", http://localhost:8104/tr/projeler/measure-sieve/ "Nasıl doğrulandı".
Look for: "22 tests run on every push" vs "43 automated tests" ("Her gönderimde 22 test çalışır" vs "43 otomatik test").
Fix: Feed both from one source.
Source: P C5, F C42

### M29 · [Major] · Decision-maker
Claim: The Query Map page gives two test counts on one page: 89 and 90.
Repro: http://localhost:8104/en/projects/sorgu-haritasi/ and http://localhost:8104/tr/projeler/sorgu-haritasi/ · "How it was verified / Nasıl doğrulandı" and "Results / Sonuçlar"; also its method page.
Look for: "89 automated tests" / "89 otomatik test" and "90 automated tests on every push" / "90 otomatik test her gönderimde"; the method page says 90.
Fix: One generated number.
Source: P C6, F C43

### M30 · [Major] · Decision-maker
Claim: "How I work" says each project page lists rules awaiting expert review under "Known limit", but no main project page has such a section.
Repro: http://localhost:8104/en/how-i-work/ "Not done yet", last bullet; search "Known limit" on the 20 pages under http://localhost:8104/en/projects/ (Turkish: "Bilinen sınır" under http://localhost:8104/tr/projeler/).
Look for: Found only on 3 method-and-privacy subpages (Duruş, Query Map, Video Work Study), none mentioning a pending expert review.
Fix: Add the section or change the sentence.
Source: P C28 only

### M31 · [Major] · Decision-maker
Claim: Emanet belongs to a different area on different pages, so the area counts do not match.
Repro: http://localhost:8104/tr/projeler/ filter "Operasyon ve Depo (5)"; http://localhost:8104/tr/rota/ filters "Operasyon ve Depo" and "İş ve Ekip". Same on http://localhost:8104/en/projects/ and http://localhost:8104/en/roadmap/.
Look for: Emanet is in "Operasyon ve Depo" on projects, in "İş ve Ekip" on the roadmap; roadmap has 4 live projects in Operations and 6 in Work and Teams, home and projects say 5 and 5.
Fix: Use one area for Emanet.
Source: P C26 only

### M32 · [Major] · Decision-maker
Claim: "How I work" counts 13 browser tools; the projects page filter shows 14.
Repro: http://localhost:8104/tr/nasil-calisiyorum/ block 3 (http://localhost:8104/en/how-i-work/); http://localhost:8104/tr/projeler/ → "Nerede çalışır: Tarayıcıda".
Look for: "Tarayıcıda çalışan 13 araçta" / "The 13 browser-based tools"; 14 cards ("Sunucuda" 6, total 20).
Fix: 14, or explain the difference.
Source: P C27 only

### M33 · [Major] · Accessibility user
Claim: In the light theme the accent teal #0d9488 used for links, section kickers, buttons and small labels is below the 4.5:1 AA minimum on white and tinted backgrounds; orange labels are lower still.
Repro: http://localhost:8104/tr/ , http://localhost:8104/tr/rehber/8d-nedir/ and http://localhost:8104/en/privacy/ · light colour scheme · computed colour of a link in running text, `.kicker`, "Dene ↗"; or run axe-core 4.10.
Look for: rgb(13, 148, 136) on rgb(255, 255, 255) = 3.74:1 (`.kicker` at 12.16 px); "Dene ↗" on #e7f4f3 = 3.32; orange #d97706 = 2.74.
Fix: Teal text about #0f766e, orange text #b45309 or darker.
Source: P C32, F C54

### M34 · [Major] · Accessibility user
Claim: The contact page scrolls sideways on a 360 px wide phone, and at 320 px other pages do too (WCAG 1.4.10 reflow).
Repro: http://localhost:8104/en/contact/ · 360×740 · read documentElement.scrollWidth; repeat at 320 px there, on http://localhost:8104/tr/ and on http://localhost:8104/en/guides/niosh-lifting-equation/.
Look for: scrollWidth 380 at 360; at 320: 355 on /tr/, 362 on the NIOSH guide, 380 on contact. Overflowing at 320: header nav and `.header-tools` (right = 355).
Fix: Let the contact grid shrink (min-width: 0) and the header tools wrap or shrink below 360 px.
Source: F C56 only

### M35 · [Major] · UI designer
Claim: On phones the home page sections below the hero have no side gutter: headings and cards start at x = 0.
Repro: http://localhost:8104/en/ · 390×844 · scroll to "Four solution areas" · read getBoundingClientRect().left of the h2s.
Look for: left = 0 for "Four solution areas", "Open evidence from three projects", "Selected live projects"; hero text about 20 px.
Fix: Apply the page's normal horizontal padding to these sections.
Source: F C55 only

### M36 · [Major] · Mobile user
Claim: At 390 px the last menu item "İletişim / Contact" is outside the visible menu.
Repro: http://localhost:8104/tr/ and http://localhost:8104/en/ (any page) · 390×844 · header without scrolling it.
Look for: Contact spans x = 360–445, "İletişim" 347–423; only a faded "İl…" fragment at the edge; the last readable item is About.
Fix: Reduce padding so five items fit, wrap, or use a menu button.
Source: P C33, F C59

### M37 · [Major] · Daily user
Claim: The blank printable meeting template gives the handwriting column only about 12% of the page width.
Repro: http://localhost:8104/tr/rehber/toplanti-tutanagi-nasil-yazilir/ · with an empty form click "Boş şablonu yazdır" · render the A4 print view to PDF.
Look for: In the first table (Bilgi / Toplantı / Tarih / Katılanlar…) the label column takes about 88% of the width, the empty value column about 12%; the filled version has the opposite proportions.
Fix: Fix the first column at about 20% for the blank print too.
Source: F C7 only

### M38 · [Major] · First-time visitor (EN)
Claim: The English home page has no section or footer link for the guides, although four English guides with calculators exist.
Repro: http://localhost:8104/en/ · page body and footer "Explore"; compare with http://localhost:8104/tr/.
Look for: No "Guides" in body or footer (Projects, Roadmap, Updates, How I work, Privacy); the Turkish footer has "Mühendislik rehberleri" and the Turkish home a guides block.
Fix: Add "Guides" to the footer and a four-card block to the home page.
Source: P C36 only

### M39 · [Major] · First-time visitor (EN)
Claim: On the English home page the three "Open demo" links in the evidence section lack the English parameter that the other demo links on the page carry.
Repro: http://localhost:8104/en/ · read the href of each "Open demo ↗" and of "Try it ↗" for the same projects (no need to open them).
Look for: https://butce.ysfdurak.com/demo/ vs …/demo/?lang=en; https://measure-sieve.ysfdurak.com/ vs …/?lang=en; https://pusula.ysfdurak.com/ vs https://ysfdurak.github.io/pusula-is-takip/?lang=en (a different host).
Fix: Use the same localised demo URL in both places.
Source: F C50 only

### M40 · [Major] · First-time visitor
Claim: On Turkish guides without a translation the "EN" switch goes to the English home page with no message, not even to the English guide list.
Repro: http://localhost:8104/tr/rehber/takt-zamani-nedir/ · click "EN"; check the switch's href on the other pages under http://localhost:8104/tr/rehber/ and on http://localhost:8104/tr/egitmenler/.
Look for: href="/en/", lands on /en/; http://localhost:8104/en/guides/ exists; the NIOSH guide goes to its English counterpart. One count says 22 guides, the other 23 pages.
Fix: Link to /en/guides/ with a "This guide is in Turkish only" note, or mark the switch.
Source: P C35, F C51

### M41 · [Major] · First-time visitor
Claim: The Turkish home page says the 26 guides are in four topic clusters and lists eight.
Repro: http://localhost:8104/tr/ · section "Uygulamalı mühendislik rehberleri"; then http://localhost:8104/tr/rehber/.
Look for: "26 rehber, dört konu kümesinde" followed by items 01–08; /tr/rehber/ says "8 uzmanlık kümesinde".
Fix: "sekiz konu kümesinde".
Source: P C25, F C48

### M42 · [Major] · Daily user
Claim: The example loaded into the meeting-minutes tool contradicts itself: the decision says the count is done before Friday's close, the action that implements it is due on Saturday.
Repro: http://localhost:8104/tr/rehber/toplanti-tutanagi-nasil-yazilir/ with the system date Tuesday 15 December 2026 · "Örneği yükle".
Look for: "Karar: C koridoru sayımı cuma kapanıştan önce yapılacak" vs row 3 "… Can Öz · 19.12.2026" (Saturday). The result depends on the day.
Fix: Derive the dates from weekdays (next Friday) instead of today + n.
Source: P C23, F C9

### M43 · [Minor] · Daily user
Claim: The same action is due "12 Aralık" in the table of good actions and "Cuma" in the sample minutes; 12 December 2026 is a Saturday.
Repro: http://localhost:8104/tr/rehber/toplanti-tutanagi-nasil-yazilir/ · table "Zayıf / Güçlü" and table "Örnek".
Look for: 8 Aralık = Salı, 9 = Çarşamba, 10 = Perşembe match 2026; "Can Öz · 12 Aralık" vs "Can Öz · Cuma" (11 December).
Fix: 11 Aralık.
Source: P C24 only

### M44 · [Minor] · Field expert
Claim: The Turkish REBA page scores neck extension only beyond 20°, while the English page scores any extension 2.
Repro: http://localhost:8104/tr/rehber/reba-nasil-hesaplanir/ and http://localhost:8104/en/guides/reba-assessment/ · second option of "Boyun" / "Neck" and the score table.
Look for: TR "20°’den fazla öne ya da arkaya"; EN "More than 20° forward, or any extension". A neck bent back 10° has no matching Turkish option.
Fix: "20°’den fazla öne ya da herhangi bir arkaya eğilme" in the option, the table and, if affected, the form.
Source: F C29 only

### M45 · [Minor] · Daily user
Claim: Just above a limit the NIOSH calculator prints a rounded LI that disagrees with its verdict: "LI = 1,00" with increased risk, although the guide says LI up to 1 is acceptable.
Repro: (a) http://localhost:8104/tr/rehber/niosh-kaldirma-denklemi/ · load the example, change Yük to `6,54`; then `13,06`. (b) http://localhost:8104/en/guides/niosh-lifting-equation/ · Load 21.7, H 25, V 75, D 25, A 0, 1 lift/min, up to 1 hour, good coupling.
Look for: (a) "LI = 1,00" with "Risk artmış"; "LI = 2,00 · iyileştirme gerekli". (b) "RWL = 21.6 kg · LI = 1.00" and "Increased risk: improvement recommended".
Fix: Classify on the displayed value, or show 3 decimals near a limit.
Source: P C40, F C11

### M46 · [Minor] · Field expert
Claim: The improved NIOSH example differs between the Turkish page (V = 70 cm, RWL 12,9, LI 0,93) and its figure caption and Excel "Örnek" sheet (72 cm, 13,0 / 0,92).
Repro: http://localhost:8104/tr/rehber/niosh-kaldirma-denklemi/ "Hangi çarpanı düzeltmeli?" and the caption below; recalculate a copy of http://localhost:8104/dosya/niosh-formu.xlsx (<calisma>/site/F/dosya/niosh-formu.xlsx), sheet "Örnek" column "Sonra"; http://localhost:8104/tr/rehber/fine-kinney-risk-analizi/.
Look for: "70 cm", "LI = 12 ÷ 12,9 ≈ 0,93" vs V 72, LI 0.9236, caption "1,84'ten 0,92'ye". English guide 72 cm and 0.92; the Fine-Kinney guide also says 0,93.
Fix: 72 cm / 13,0 / 0,92 everywhere.
Source: P C39, F C26

### M47 · [Minor] · Field expert
Claim: The distance multiplier of the worked example is 0.89 in the guide and calculator but 0.90 in the guide's own Excel file.
Repro: http://localhost:8104/en/guides/niosh-lifting-equation/ · load the example, read DM; recalculate a copy of http://localhost:8104/dosya/niosh-worksheet.xlsx (<calisma>/site/F/dosya/niosh-worksheet.xlsx), sheet "Example" C16, displayed value.
Look for: Page "0.82 + 4.5 ÷ 60 · 0.89"; Excel shows 0.90.
Fix: Round half up consistently, or show three decimals.
Source: F C18 only

### M48 · [Minor] · Field expert
Claim: Both NIOSH guides omit the limit for vertical travel: they list only H, V and A, but the calculator and files return zero above D = 175 cm.
Repro: http://localhost:8104/en/guides/niosh-lifting-equation/ · H 30, V 20, D 176 · read "Limits:"; http://localhost:8104/tr/rehber/niosh-kaldirma-denklemi/ · paragraph "Sınırlar", calculator with D 180.
Look for: "if H is over 63 cm, V over 175 cm or A over 135°" / "H 63 cm'yi, V 175 cm'yi veya A 135°'yi aşarsa"; result "RWL = 0.0 kg · LI = ∞", DM 0.00; the PDFs state "0 if over 175" / "175'ten fazlaysa 0".
Fix: Add D > 175 cm to both guides.
Source: P C54, F C28

### M49 · [Minor] · Field expert
Claim: The NIOSH PDFs use three LI bands while the page, calculator and Excel file use four.
Repro: Last line of http://localhost:8104/dosya/niosh-formu.pdf (<calisma>/site/F/dosya/niosh-formu.pdf) and http://localhost:8104/dosya/niosh-worksheet.pdf (<calisma>/site/F/dosya/niosh-worksheet.pdf); compare http://localhost:8104/tr/rehber/niosh-kaldirma-denklemi/ "LI nasıl yorumlanır?".
Look for: "1–3: risk artmış, iyileştir" vs "1 < LI ≤ 2 … önerilir", "2 < LI ≤ 3 … gerekli".
Fix: Four bands in the PDF.
Source: P C52 only

### M50 · [Minor] · Field expert
Claim: The Turkish NIOSH guide presents the four LI bands without saying they are not from NIOSH; the English guide says so.
Repro: http://localhost:8104/tr/rehber/niosh-kaldirma-denklemi/ "LI nasıl yorumlanır?" vs http://localhost:8104/en/guides/niosh-lifting-equation/ "How to read the lifting index".
Look for: "NIOSH itself only states that the risk rises above LI 1. The bands above are a common practical reading" exists only in English.
Fix: Translate the note.
Source: P C53 only

### M51 · [Minor] · Field expert
Claim: The Turkish NIOSH PDF labels the row-name column "Bölge" (body region), although the rows are load, distances and multipliers.
Repro: http://localhost:8104/dosya/niosh-formu.pdf (<calisma>/site/F/dosya/niosh-formu.pdf) · tables 1 and 2; compare http://localhost:8104/dosya/niosh-worksheet.pdf (<calisma>/site/F/dosya/niosh-worksheet.pdf).
Look for: Header "Bölge" above "Yük, H, V, D, A, F, Kavrama" and "HM … CM"; the English PDF says "Item".
Fix: "Ölçü" and "Çarpan".
Source: P C51 only

### M52 · [Minor] · Daily user
Claim: The Turkish NIOSH workbook has a sheet tab named "Siklik" instead of "Sıklık".
Repro: http://localhost:8104/dosya/niosh-formu.xlsx (<calisma>/site/F/dosya/niosh-formu.xlsx) · list the sheet tabs.
Look for: "NIOSH formu", "Örnek", "Siklik".
Fix: Rename to "Sıklık" and update the formula references.
Source: F C17 only

### M53 · [Minor] · Field expert
Claim: The Turkish WBGT, noise, OWAS, RULA and ROSA guides have no sources section although they give limit values and scoring tables; the Turkish WBGT page also does not say where its reference values come from, while the English one does.
Repro: http://localhost:8104/tr/rehber/isi-stresi-wbgt/ "Referans değerler" and page end vs http://localhost:8104/en/guides/wbgt-heat-stress/; http://localhost:8104/tr/rehber/gurultu-maruziyeti-hesaplama/ and the OWAS, RULA and ROSA guides linked from http://localhost:8104/tr/rehber/ · look for "Kaynaklar".
Look for: No "Kaynaklar" heading on the five; the REBA, NIOSH, Fine-Kinney, takt and time-study guides have one. The English WBGT guide says the values come from the ISO 7243 curves and cites ISO 7243:2017.
Fix: Add the regulation, ISO 7243 and the method papers; translate the WBGT note.
Source: P C55, F C41

### M54 · [Minor] · Field expert
Claim: The WBGT guide says one workload class down raises the reference by "roughly 1 to 2.5 °C", but its own table has larger steps.
Repro: http://localhost:8104/en/guides/wbgt-heat-stress/ · "Types of control" and the reference table.
Look for: Not acclimatised: moderate 25.0 → light 28.1 (3.1), light 28.1 → resting 30.8 (2.7), very heavy 21.6 → heavy 23.0; acclimatised: largest step 2.6.
Fix: "roughly 1 to 3 °C".
Source: P C56, F C38

### M55 · [Minor] · Daily user
Claim: The WBGT calculator prints "+0,0 °C" with "Referans aşıldı" and "-0,0 °C" with "yakın" for the same displayed WBGT and reference.
Repro: http://localhost:8104/tr/rehber/isi-stresi-wbgt/ · indoor, Ağır, alışık, yaş 24, glob `32,7`, then `32,6`.
Look for: "WBGT = 26,6 °C · Referans aşıldı … Fark +0,0" vs "… Fark -0,0"; reference 26,6.
Fix: Compare rounded values and never print "-0,0".
Source: P C41 only

### M56 · [Minor] · Chaos user
Claim: The WBGT calculator accepts a wet-bulb temperature well above both the globe and dry-bulb readings and gives a verdict without a warning.
Repro: http://localhost:8104/tr/rehber/isi-stresi-wbgt/ · yaş 40, glob 20, kuru 30.
Look for: "WBGT = 34,0 °C · Referans belirgin aşıldı", no warning.
Fix: Warn "Yaş termometre glob/kuru değerden yüksek; ölçümü kontrol et".
Source: P C42 only

### M57 · [Minor] · Field expert
Claim: The line-balance calculator names a "Darboğaz" even when every station meets takt, against the guide's own definition.
Repro: http://localhost:8104/tr/rehber/hat-dengeleme-yamazumi/ · click "Dengelenmiş örnek" (13 13 14 8), or enter `14 14 14`. Same on http://localhost:8104/en/guides/yamazumi-line-balancing/.
Look for: "Bütün istasyonlar takta yetişiyor" with "Darboğaz istasyon 3, 14,0 sn"; guide: "Yükü takttan fazla olan istasyon darboğazdır".
Fix: Label it "En yüklü istasyon" when no station is above takt.
Source: P C43 only

### M58 · [Minor] · Daily user
Claim: The line-balance calculator's rounding hides the difference it reports: 100% efficiency and a bottleneck equal to takt, with one station above takt.
Repro: http://localhost:8104/tr/rehber/hat-dengeleme-yamazumi/ · loads `14,04 14`, takt 14.
Look for: 100% efficiency, bottleneck "14,0 sn" and "1 istasyon taktın üstünde" together.
Fix: One decimal for efficiency above 99%, two decimals for a load within 0.05 s of takt.
Source: P C44 only

### M59 · [Minor] · Daily user
Claim: The takt calculator rounds away the reason for the extra person and writes the same people count in two formats.
Repro: http://localhost:8104/tr/rehber/takt-zamani-nedir/ · default values · set "Bir adedin toplam standart süresi" to `42,3` (then `42`, then `14,01`); separately set duruş to 479.
Look for: "Gereken kişi 3,0 → 4" (with 42: "3,0 → 3"); "1,0 → 2"; with 479 "1.500,0 → 1500" and takt "0,0 sn / adet".
Fix: Two decimals when the first hides the excess; same number format on both sides.
Source: P C47, F C10

### M60 · [Minor] · Field expert
Claim: The takt guide suggests redistributing the work to run with three people, although the stated work content exceeds three times the takt.
Repro: http://localhost:8104/tr/rehber/takt-zamani-nedir/ · "Kaç kişi gerekir?".
Look for: "İşi yeniden dağıtarak üç kişiyle yapılabilir mi"; takt 14 s, work content 50 s.
Fix: "iş içeriğini 42 sn'ye indirirsek üç kişiyle yapılabilir".
Source: F C37 only

### M61 · [Minor] · Daily user
Claim: The English calculators reject a decimal comma with a range message that does not name the problem.
Repro: http://localhost:8104/en/guides/niosh-lifting-equation/ · Load `1,5`.
Look for: "Load (kg): enter a number between 0.1 and 200."
Fix: "Use a dot for decimals (1.5)".
Source: P C45 only

### M62 · [Minor] · Daily user
Claim: The time-study calculator gives wrong reasons when observations are separated by commas.
Repro: http://localhost:8104/tr/rehber/zaman-etudu-nasil-yapilir/ · observations `12,4, 11,8, 13,1`, then `12,4,11,8,13,1`.
Look for: "Gözlemlerde sayı olmayan ya da sıfır değer var." and "En az 2 gözlem gir."
Fix: "Gözlemleri virgülle değil boşluk ya da ; ile ayır."
Source: P C46 only

### M63 · [Minor] · Field expert
Claim: Fine-Kinney scores under 1 are rounded so that the shown product is wrong.
Repro: http://localhost:8104/tr/rehber/fine-kinney-risk-analizi/ · O 0,5, F 0,5, Ş 1, then Ş 3.
Look for: "0,5 × 0,5 × 1 = 0,3" and "0,5 × 0,5 × 3 = 0,8" (exact: 0,25 and 0,75).
Fix: Show up to two decimals.
Source: P C48 only

### M64 · [Minor] · Field expert
Claim: Fine-Kinney class limits overlap in the printed tables: 70, 200 and 400 belong to two classes as written, while the calculator puts them in the higher one.
Repro: http://localhost:8104/tr/rehber/fine-kinney-risk-analizi/ · select 10 × 1 × 7 · "Risk sınıfları"; also <calisma>/site/F/dosya/fine-kinney-tablosu.xlsx and <calisma>/site/F/dosya/fine-kinney-tablosu.pdf.
Look for: Table "20 – 70 Olası" and "70 – 200 Önemli"; calculator 70 → "Önemli", 200 → "Yüksek".
Fix: "20 – 70’ten az", "70 – 200’den az" and so on.
Source: F C39 only

### M65 · [Minor] · Field expert
Claim: The Fine-Kinney guide's app screenshot uses another class name for 200–400 than the guide and its caption: "Esaslı" instead of "Yüksek".
Repro: http://localhost:8104/tr/rehber/fine-kinney-risk-analizi/ · Kalkan screenshot and caption; same image on http://localhost:8104/tr/rehber/fmea-nedir/.
Look for: Image "270 · Esaslı", "240 · Esaslı"; caption "200–400 yüksek".
Fix: One class name in app and guide.
Source: P C57, F C40

### M66 · [Minor] · Field expert
Claim: The Fine-Kinney workbook calculates the residual risk number but not its class, although it gives both before the action.
Repro: http://localhost:8104/dosya/fine-kinney-tablosu.xlsx (<calisma>/site/F/dosya/fine-kinney-tablosu.xlsx) · sheet "Risk tablosu" · columns H–I and P.
Look for: Headers H "Risk", I "Sınıf"; only P "Kalan risk", nothing after P.
Fix: Add a "Kalan sınıf" column with the same thresholds.
Source: F C15 only

### M67 · [Minor] · Field expert
Claim: The Fine-Kinney and NIOSH workbooks have no field for assessment date or assessor/team, while the PDF versions do.
Repro: Compare the header area of <calisma>/site/F/dosya/fine-kinney-tablosu.xlsx with <calisma>/site/F/dosya/fine-kinney-tablosu.pdf, and <calisma>/site/F/dosya/niosh-formu.xlsx with <calisma>/site/F/dosya/niosh-formu.pdf (served under http://localhost:8104/dosya/).
Look for: PDF: "İşyeri / bölüm", "Değerlendirme ekibi", "Tarih". XLSX rows 1–4: title, instruction, column headings only; NIOSH xlsx only "Job / station".
Fix: Add the same header lines to the workbooks.
Source: F C16 only

### M68 · [Minor] · Daily user
Claim: A printed calculator result carries no date, job/station name or assessor.
Repro: http://localhost:8104/en/guides/niosh-lifting-equation/ · "Load the example" · "Print" (render to PDF); same for REBA, takt, 8D and FMEA.
Look for: The A4 page has title, inputs, result and page URL only; the downloadable PDF worksheet has Job / Assessor / Date lines.
Fix: Print today's date and blank Job/station and Assessor lines.
Source: F C12 only

### M69 · [Minor] · Field expert
Claim: The caption of the standard-work combination screenshot says it shows manual work, walking and machine time, but every bar in the image is manual work.
Repro: http://localhost:8104/tr/rehber/standart-is-kombinasyon-tablosu/ · Video İş Etüdü figure, legend and caption.
Look for: Caption "el işi, yürüme ve makine süresi aynı zaman ekseninde"; five identical solid bars, "Operatör süresi 16,824 sn · çevrim 16,824 sn".
Fix: Use a study with machine and walking steps.
Source: F C35 only

### M70 · [Minor] · Field expert
Claim: The work-sampling guide says 46% of the time adds no value, leaving out the 11% "Diğer" category, although only the 43% loading category is labelled value-adding.
Repro: http://localhost:8104/tr/rehber/is-orneklemesi-nedir/ · categories and "5. Sonucu kullanın".
Look for: "Yükleme ve boşaltma (katma değerli iş)" 43% vs "zamanın %46’sı (boş sürüş %27 + bekleme %19) katma değer üretmiyor".
Fix: 57% including other, or "%46 boş sürüş ve bekleme".
Source: F C36 only

### M71 · [Minor] · Privacy-minded visitor
Claim: The privacy policy does not mention that guide worksheets (FMEA, 5 Neden, 8D, meeting minutes with names) are saved in the browser.
Repro: http://localhost:8104/tr/rehber/fmea-nedir/ · add a row, reload, read localStorage; then http://localhost:8104/tr/gizlilik/ section 1.
Look for: The row stays; key `ka-rpn-v1`; the policy names only the theme (`tema`) and the measurement ID.
Fix: Add one line: what is kept and how to delete it ("Temizle").
Source: P C31 only

### M72 · [Minor] · Decision-maker
Claim: The four area cards on the home page add up to 19 live projects while the headline says 20.
Repro: http://localhost:8104/en/ · "n live" on the four cards; then http://localhost:8104/en/projects/.
Look for: 5 + 7 + 5 + 2 = 19; "20 live projects"; a fifth category "Side projects (1)" (Kıvılcım) is shown only on the projects page.
Fix: Add the side-project card or a note.
Source: F C46 only

### M73 · [Minor] · First-time visitor
Claim: Kıvılcım cannot be reached with the roadmap's area filter: its area "Yan projeler" has no button.
Repro: http://localhost:8104/tr/rota/ · click each area and add the counts; compare the stage counters.
Look for: 11 + 9 + 10 + 6 = 36; stage counters 20+4+3+4+6 = 37.
Fix: Add "05 Yan projeler" as on the projects page.
Source: P C59 only

### M74 · [Minor] · First-time visitor
Claim: The roadmap says projects in the Pilot stage have a live demo, but two of four have no demo link.
Repro: http://localhost:8104/tr/rota/ or http://localhost:8104/en/roadmap/ · filter "Pilot / test".
Look for: "Demosu yayında; …" / "The demo is live"; "Dene" only on Kalkan and Zimmet; TPM – Arıza Defteri (text says it is live) and Ünite Atölyesi (no public demo) have none.
Fix: Add the link for TPM; move or re-describe Ünite Atölyesi.
Source: P C58 only

### M75 · [Minor] · Decision-maker
Claim: The English site gives the author's job title as "Process and System Leaning Executive".
Repro: http://localhost:8104/en/ and http://localhost:8104/en/about/ · first paragraph; compare the Turkish home page.
Look for: "I work as a Process and System Leaning Executive"; Turkish "süreç ve sistem yalınlaştırma yöneticisi".
Fix: "Lean Process and Systems Manager", or the title the author uses elsewhere.
Source: F C49 only

### M76 · [Minor] · First-time visitor
Claim: The budget project has three names.
Repro: http://localhost:8104/tr/projeler/, evidence card on http://localhost:8104/tr/, http://localhost:8104/tr/rota/; English http://localhost:8104/en/projects/, http://localhost:8104/en/, http://localhost:8104/en/roadmap/.
Look for: "Bütçe Sapması", "Bütçe Sapması ve Aylık Kapanış", "Bütçe Sapma Raporlama"; "Bütçe Sapması – Budget Variance Reporting", "Budget Variance and Monthly Close", "Budget Variance Reporting".
Fix: One name.
Source: P C60 only

### M77 · [Minor] · First-time visitor
Claim: The Turkish Kesit page says four tools while describing five.
Repro: http://localhost:8104/tr/projeler/kesit/ · "Problem" block and title.
Look for: "Dört aracı aynı iş senaryosu üzerinde birbirine bağlayan…" under "Kesit (SQL, Power BI, Python, İstatistik, Excel)"; English says "these tools".
Fix: "Bu araçları".
Source: P C61 only

### M78 · [Minor] · English reader
Claim: A Turkish word is left in the English tech summary.
Repro: http://localhost:8104/en/projects/sentetik-veri-atolyesi/ · "Tech summary".
Look for: "SQL (6 diyalekt)".
Fix: "SQL (6 dialects)".
Source: P C62 only

### M79 · [Minor] · English reader
Claim: The English privacy policy shows its date as "07.12.2026", a different format from the rest of the English site.
Repro: http://localhost:8104/en/privacy/ · first paragraph.
Look for: "Last updated: 07.12.2026."; elsewhere "15 December 2026".
Fix: "7 December 2026".
Source: P C63 only

### M80 · [Minor] · Returning visitor (EN)
Claim: The English Updates page shows no guides, although the four English guides are dated 15 December 2026; the Turkish one lists guides.
Repro: http://localhost:8104/en/updates/ vs http://localhost:8104/tr/yenilikler/.
Look for: No NIOSH, REBA, WBGT or Yamazumi entry; subtitle "New projects and status changes".
Fix: Include English guides.
Source: P C37 only

### M81 · [Minor] · First-time visitor (EN)
Claim: The English guides page says more guides are available in Turkish but does not link to them, and the English search gives no hint of Turkish matches.
Repro: http://localhost:8104/en/guides/ · intro and the links in the main content; press / and search `noise`, `OEE`, `FMEA`, `5S`.
Look for: No link to /tr/rehber/ in the main content; "No results. Try a different word."
Fix: Link the sentence to the Turkish guides and show Turkish matches as a fallback.
Source: F C52 only

### M82 · [Minor] · First-time visitor
Claim: The contact form accepts an empty message and opens the mail app with an empty body.
Repro: http://localhost:8104/en/contact/ · without typing, click "✉ Open in my email app" and capture the navigation (do not send anything).
Look for: mailto:contact@ysfdurak.com?subject=In-company%20setup%20%2F%20pilot&body= ; no validation message.
Fix: Ask for a message first, or prefill a short template.
Source: F C53 only

### M83 · [Minor] · Daily user
Claim: Filters with no match on the projects page show an empty list with only "0 proje gösteriliyor" and no way to reset in place.
Repro: http://localhost:8104/tr/projeler/ · "Yan projeler (1)" + "Sunucuda (giriş/deneme alanı)".
Look for: No cards; small status line only.
Fix: "Bu iki filtreye uyan proje yok. Filtreleri temizle".
Source: P C64 only

### M84 · [Minor] · Mobile user
Claim: On a phone the score column of the REBA scoring tables is outside the visible area, with no cue that the table scrolls.
Repro: http://localhost:8104/en/guides/reba-assessment/ · 390×844 · "Step 1", "Load score", "Coupling score".
Look for: "Score" column starts at x = 507, 465 and 505 while the table wrapper ends at 370 (table width 560).
Fix: Let two- and three-column tables shrink to the screen, or add a scroll shadow.
Source: F C57 only

### M85 · [Minor] · Mobile user
Claim: In the REBA calculator the score sits far below the first field on a phone, so it cannot be seen while the upper fields are changed.
Repro: http://localhost:8104/en/guides/reba-assessment/ · 390×844 · change Trunk; measure from `[name=govde]` to `.ka-sonuc`.
Look for: 1319 px against an 844 px viewport; page text "update as you go".
Fix: Keep a sticky score bar while the calculator is in view.
Source: F C58 only

### M86 · [Minor] · Mobile user
Claim: The two-row header stays on top while scrolling at phone width and covers calculator fields.
Repro: http://localhost:8104/tr/rehber/niosh-kaldirma-denklemi/ · 390×844 · scroll to the calculator.
Look for: Logo row plus menu row fixed at the top, about 118 px of 844 (14%).
Fix: Hide the menu row on scroll down, or keep only one row sticky.
Source: P C34 only

### M87 · [Minor] · UI designer
Claim: Buttons of the calculators and forms render in Arial while the rest of the site uses Plus Jakarta Sans.
Repro: http://localhost:8104/tr/rehber/takt-zamani-nedir/ · computed font-family of the "Rehberdeki örneği yükle" button and of the "Ücretsiz dene" link.
Look for: Arial on `button.btn`; "Plus Jakarta Sans Variable" on `a.btn` and body.
Fix: `font: inherit` on buttons.
Source: F C60 only

## Hypotheses (not for verification)
- WBGT reference values come from the ISO 7243 curves and differ from the rounded simplified table of ISO 7243:2017 an auditor may hold (for example resting or very heavy, not acclimatised); the Turkish guide does not say so. Worth one sentence?
- "V = 75 cm (bel hizası)": 75 cm is knuckle height (the English page says so). Would a safety specialist object?
- REBA activity: the example scores the lift as small-range repetition; "rapid large changes in posture" may fit better, or both (+2).
- Fine-Kinney example 2 lowers frequency from 10 to 6 after "saatlik rotasyon"; by the page's scale 6 is "günde birkaç kez". Optimistic?
- The 7 israf example removes all the time of finding the order on screen (14 s waste in total), but scanning the barcode still takes time.
- The OEE example has an 8-hour shift with no break, while the guide says planned breaks are deducted.
- EN WBGT and NIOSH calculators are metric only; US readers work in °F, lb and in.
- Search covers titles and descriptions only: "verimlilik" and "kpi" give no result.
- The standard-work guide names the job instruction as the third standard-work document; Toyota sources usually name the process capacity sheet.
- Mixed "siz" and "sen" forms inside one Turkish page (takt guide: "çıkarmanız" and "gir") may read as careless.
- Almost all Roadmap and Updates entries are dated 15 December 2026, so "newest first" tells a visitor little.
- The hero image shows a study reporting "Steps insufficient: 4", which may undercut the tool.
- Project names such as Aday Atölyesi, Diyalog Atölyesi and Emanet carry no English gloss on the English site.
- Noise (LEX,8h) and work-sampling calculators would fit; those guides have formulas but no calculator.
- Live demos, GitHub and "How it was verified" links were not opened, so their language and content are unverified, including the demo language without ?lang=en.
- Excel's Protected View behaviour with missing cached values was inferred, not seen in Excel.
