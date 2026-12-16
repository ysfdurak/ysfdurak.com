# Candidates (merged) · Sırdaş v1.2.7

Tables in backticks: `|` between cells = TAB, ` / ` between rows = new line.
Load the Turkish page with browser locale tr-TR (an English browser is redirected to /en/). Number factor and date shift are random per session unless a step sets the factor.
Start each candidate on a freshly loaded page.

### M1 · [Blocker] · Daily user / data protection
Claim: When a number column is scaled (or turned into ranges), the same real amounts in other cells stay visible, although "Seçtiğim değerler başka hücrede geçerse orada da gizle" is ticked and step 2 shows the green "Açık kalan gizli değer bulunmadı."
Repro: http://localhost:8103/ (browser locale tr-TR) · 1280x900 · 1. "Tablo yapıştır", paste, "Tablo yap": `Proje|Tutar|KDV dahil|Açıklama / A|412345|412345|Sözleşme bedeli 412.345 TL / B|268500|300000|bedel 268500`. 2. Click column letter B (action stays Katsayıyla ölçekle). 3. Read the grid and step 2, then "Bu sayfayı kopyala". 4. Repeat with the action Aralığa çevir. Second table: `Operasyon|Maliyet|Not / Kuzey Hattı|45250|Fatura 45.250 TL geldi / Mavi Köprü|3000|3000 TL ödendi / Demir Yol|90|-`, click A and B.
Look for: C2 still "412345", D2 "412.345 TL", D3 "268500"; second table C2 "Fatura 45.250 TL geldi", C3 "3000 TL ödendi"; green banner present. The pair real/scaled gives the factor.
Fix: Search other cells for real values of scaled/ranged columns in all written forms (45250, 45.250, 45.250,00); scale or tag them, or list them in step 2 as open; no green banner while one remains.
Source: P C1, F C1

### M2 · [Blocker] · Manager / daily user
Claim: In a multi-sheet workbook the totals sheet goes out with real figures while the detail sheet is scaled, with the green "no hidden value left" banner.
Repro: http://localhost:8103/ (browser locale tr-TR) · 1280x900 · 1. "Dosya aç" <calisma>/sirdas/F/maliyet.xlsx. 2. Click A, B on sheet Maliyet. 3. Read step 2. 4. "Excel'e aktar" and open sheet "Sayfa 2".
Look for: Sayfa 1 B2 = scaled value, Sayfa 2 B2 = 45250 and B3 = 50250 (real), both sheets keyed by the same label [OPERASYON_1]; step 2 lists "Özet › Maliyet" only under "Aynı bırakılanlar".
Fix: Warn in red when a value or same-named column in another sheet equals a hidden value, and offer "hide there too".
Source: F C2

### M3 · [Blocker] · Daily user
Claim: An uppercase spelling of a hidden name that contains the letter i is not hidden and is not reported.
Repro: http://localhost:8103/en/ (browser locale en-US) · 1280x900 · 1. "Paste table", paste, "Make table": `Client|Note / Blue Bridge|BLUE BRIDGE late / Siemens|SIEMENS pump / MIGROS|Migros`. 2. Click column letter A. Repeat on the Turkish page (http://localhost:8103/, locale tr-TR).
Look for: Column B still shows "BLUE BRIDGE late", "SIEMENS pump", "Migros"; step 2 "No hidden value is left visible." Same result on the Turkish page.
Fix: Match with both Turkish and Latin case folding (i/İ/I/ı treated as equal).
Source: P C2

### M4 · [Blocker] · Daily user
Claim: In a table, a hidden name followed directly by a Turkish suffix stays visible with no warning.
Repro: http://localhost:8103/ (browser locale tr-TR) · 1280x900 · 1. "Tablo yapıştır", paste, "Tablo yap": `Operasyon|Not / Mavi Köprü|Mavi Köprüde iş var; Mavi Köprünün ekibi / Demir Yol|Demir Yolun ekibi / Kuzey Hattı|Kuzey Hattının bütçesi; Kuzey Hattındaki iş`. 2. Click column letter A.
Look for: Column B is unchanged (all names readable); "Açık kalan gizli değer bulunmadı."
Fix: Match hidden value + Turkish suffix; at least list such near matches as "still visible" in step 2.
Source: P C3

### M5 · [Blocker] · Daily user
Claim: With "Biçimi koru", a picture on a worksheet is reported as removed but its original bytes are still in the downloaded xlsx.
Repro: http://localhost:8103/ (browser locale tr-TR) · 1280x900 · 1. "Dosya aç" <calisma>/sirdas/P/in/x_image.xlsx. 2. Click column A. 3. "Excel'e aktar" (Biçimi koru on). 4. Unzip the download; compare with <calisma>/sirdas/P/in/Zumrut-Konak.png.
Look for: Message "Temizlenenler: 1 görsel."; the zip contains xl/media/image1.png, md5 d51273152a27aa1c9877dc592eaa89a7 = the original Zumrut-Konak.png.
Fix: Delete xl/media parts, not only the drawing.
Source: P C4

### M6 · [Blocker] · Daily user
Claim: A formula column computed from a scaled column is exported with its real cached result, which gives the hidden amount away, without a warning.
Repro: http://localhost:8103/ (browser locale tr-TR) · 1280x900 · 1. "Dosya aç" <calisma>/sirdas/P/in/x_rich.xlsx (B2 = 412345, C4 is =B2*0.2). 2. Click columns A and B. 3. "Excel'e aktar", open the file.
Look for: C4 = 82469 (= 412345 x 0.2); step 2 says "Açık kalan gizli değer bulunmadı" and lists the column only under "Aynı bırakılanlar".
Fix: Detect formulas that reference a hidden column; scale them too or warn "KDV is computed from Tutar".
Source: P C5

### M7 · [Blocker] · Daily user
Claim: With a shifted date column, the same real date in a note stays visible and nothing warns; the pair reveals the hidden shift.
Repro: http://localhost:8103/ (browser locale tr-TR) · 1280x900 · 1. "Tablo yapıştır", paste, "Tablo yap": `Operasyon|Tarih|Not / Demir Yol|16.03.2026|02.03.2026 başlangıç / Mavi Köprü|02.03.2026|x`. 2. Click column B (Tarihi kaydır).
Look for: C2 still "02.03.2026 başlangıç"; green "Açık kalan gizli değer bulunmadı."
Fix: Shift or flag the same dates in other cells.
Source: P C7

### M8 · [Blocker] · Daily user
Claim: When a date column is tagged, the identical date text in another cell is not tagged and not reported (numbers with the same setting are).
Repro: http://localhost:8103/ (browser locale tr-TR) · 1280x900 · 1. "Tablo yapıştır", paste, "Tablo yap": `Proje|Tarih|Not / A|02.03.2026|Teslim 02.03.2026 / B|03.04.2026|x`. 2. Click column B, set its action to "Etiketle".
Look for: B2 = [TARIH_1], C2 still "Teslim 02.03.2026"; "Açık kalan gizli değer bulunmadı."
Fix: Spread date tags like other tags, in all usual date spellings.
Source: P C6

### M9 · [Blocker] · Daily user / data protection / Office formats expert
Claim: Word headers, footers, comments and footnotes, and PowerPoint speaker notes and chart labels, are sent but never shown in the text to review, so a value that exists only there leaves unseen.
Repro: http://localhost:8103/ (browser locale tr-TR) · 1280x900 · Word: 1. "Dosya aç" <calisma>/sirdas/P/in/ustbilgi.docx. 2. Read "Asıl metin" and "Yapay zekâya gidecek metin". 3. Select "Proje Atlas", "Seçimi maskele", "Word indir". 4. Unzip. Same with <calisma>/sirdas/P/in/yorum.docx (comment "ALFA-7") and <calisma>/sirdas/F/izleme.docx (header "kırmızı vadi teklif dosyası, marj 18 puan", comment "kırmızı vadi ile karıştırma"; mask "Zümrüt Projesi"). PowerPoint: 1. Open <calisma>/sirdas/P/in/zengin.pptx. 2. Read "Asıl metin". 3. Mask "Zümrüt Konak", "PowerPoint indir", unzip. Also compare the note and chart labels in <calisma>/sirdas/F/zumrut.pptx with the source text.
Look for: ustbilgi.docx: "Baltacı özel" (footer) and "gizli 987654" (header) appear nowhere on the page but are in word/footer1.xml and word/header1.xml; step 2 says "Açık kalan gizli değer bulunmadı". izleme.docx: Asıl metin has three lines only; header and comment text are in header1.xml and comments.xml. zengin.pptx: "Baltacı özel notu 77777" is not on the page but is in ppt/notesSlides/notesSlide1.xml; no message mentions notes.
Fix: Add sections for headers, footers, comments, footnotes, notes (per slide) and charts to the source and preview panes so they can be read and selected.
Source: P C8, P C9, F C25

### M10 · [Blocker] · Daily user / Office formats expert
Claim: A hidden name split by a line break or tab in Word/PowerPoint is not masked, and the check does not report it.
Repro: http://localhost:8103/ (browser locale tr-TR) · 1280x900 · PowerPoint: 1. "Dosya aç" <calisma>/sirdas/P/in/zengin.pptx. 2. Select "Zümrüt Konak" in the source text, "Seçimi maskele". 3. "PowerPoint indir", unzip slide1.xml. Word: the same with <calisma>/sirdas/P/in/zengin.docx; and <calisma>/sirdas/F/zumrut.docx, mask "Zümrüt Projesi", read the paragraph "Satır sonu:".
Look for: pptx preview "ZümrütKonak satır" (break dropped, words glued); slide1.xml has <a:t>Zümrüt</a:t>…<a:br/>…<a:t>Konak satır; "Açık kalan gizli değer bulunmadı". zumrut.docx preview "Satır sonu: ZümrütProjesi devam."; banner green.
Fix: Read breaks and tabs (w:br, w:tab, a:br) as white space when matching and show them as line breaks.
Source: P C10, F C27

### M11 · [Blocker] · Office formats expert / data protection
Claim: In a Word file with tracked changes, a masked name that was inserted right after deleted text stays in the downloaded document in clear, with the green banner.
Repro: http://localhost:8103/ (browser locale tr-TR) · 1280x900 · 1. "Dosya aç" <calisma>/sirdas/F/izleme.docx. 2. Select "Zümrüt Projesi" in the first line of Asıl metin, "Seçimi maskele". 3. Read line 2 and step 2. 4. "Word indir", unzip and read word/document.xml.
Look for: Preview: "Müşteri: [AD_1]Zümrüt Projesi"; downloaded document.xml has <w:ins>…Zümrüt Projesi…; banner "Açık kalan gizli değer bulunmadı."
Fix: Treat run groups of w:del and w:ins as separate text, and run the final check on each separately; offer to accept all changes.
Source: F C7

### M12 · [Blocker] · First-time visitor / daily user
Claim: The built-in sample's key (labels, number factor, date shift) stays active when own text, an own file or an own key is loaded: made-up sample names are in the user's ledger and mask words the user did not choose, and real numbers and dates in a pasted answer are altered although nothing was scaled or shifted.
Repro: http://localhost:8103/ (browser locale tr-TR) · 1280x900 · (a) Fresh page, tab "Metin", automatic finding on, type "Mehmet Öztürk 14.03.2026 tarihinde 1.250.000 TL ödedi."; paste into step 3 "[AD_1] 14.03.2026 tarihinde 1.250.000 TL ödedi, 2.400 adet aldı." (b) Fresh page, tab "Metin", type "KEREM TAN imzaladı."; read the output and the ledger. (c) Fresh page, tab "Alanlar", open <calisma>/sirdas/P/in/v.json, tick nothing. (d) Fresh page, load the key <calisma>/sirdas/F/key_op.json (password 12345678), read the ledger.
Look for: (a) The sent text keeps the date and amount, but the result shows a different date, amount and quantity, e.g. "Mehmet Öztürk 15.03.2025 tarihinde 2.009.646 TL ödedi, 3.859 adet aldı." and "1 tarih geri kaydırıldı, 2 sayı geri çevrildi" (numbers vary per load). (b) "[SORUMLU_2] imzaladı."; ledger contains Proje Atlas, Kuzey Hattı, Selin Aksoy, Malzeme gecikti and "Sayı katsayısı 1 sütunda". (c) "GİZLENEN 6", output already has [OPERASYON_3], [SORUMLU_1]. (d) Sample entries are merged with the own key.
Fix: Start a clean session (no sample labels, factor or shift) on the first own text, file or key; convert numbers only if this session scaled a number the user supplied.
Source: P C36, F C4, F C31

### M13 · [Blocker] · Daily user
Claim: Opening the masked workbook back changes figures that were never masked: the untouched Özet sheet returns for example 61918 instead of 45250.
Repro: http://localhost:8103/ (browser locale tr-TR) · 1280x900 · 1. "Dosya aç" <calisma>/sirdas/F/maliyet.xlsx, click A, B, "Excel'e aktar". 2. "Yanıt dosyasını aç", choose the file just downloaded, unmodified. 3. Open sirdas-acilmis.xlsx, sheet Özet.
Look for: Özet B2 and B3 are no longer 45250 and 50250 (61918 and 68760 in one run, 18976 and 21072.7 in another; depends on the factor). Status says only "… hücre geri açıldı".
Fix: Record per sheet and column which were scaled and unscale only those; do not match by header text across sheets.
Source: F C3

### M14 · [Blocker] · Daily user
Claim: A restored JSON file divides numbers that were never masked.
Repro: http://localhost:8103/ (browser locale tr-TR) · 1280x900 · 1. Tab "Alanlar", open <calisma>/sirdas/P/in/v.json. 2. Tick operasyon, tutar, tarih only; set "Sayı katsayısı" to 2,5, "Uygula". 3. "JSON indir". 4. Open that file unchanged as the answer ("Yanıt dosyasını aç").
Look for: musteri.maas 45000.5 becomes 18000.2; para "1.250.000,50 TL" becomes "500.000,2 TL"; "tutar":1 becomes 0.4. All were sent unmasked.
Fix: Remember the masked paths and convert only those.
Source: P C22

### M15 · [Blocker] · Daily user
Claim: In a pasted answer, numbers and dates that were sent unmasked are also "converted back" and become wrong.
Repro: http://localhost:8103/ (browser locale tr-TR) · 1280x900 · 1. "Tablo yapıştır", paste, "Tablo yap": `Operasyon|Tutar|Tarih|Not / Demir Yol|1500|16.03.2026|850 TL harcadı, 02.03.2026 başlangıç`. 2. Click A, B, C; set "Sayı katsayısı" to 2, "Uygula". 3. "Bu sayfayı kopyala" and paste the copy as the answer in step 3.
Look for: Note comes back as "425 TL harcadı" and a date other than 02.03.2026.
Fix: Leave a number or date alone if it occurs unmasked in what was sent.
Source: P C23

### M16 · [Blocker] · Daily user / Office formats expert
Claim: When an AI answer arrives as a Word or Excel file, scaled amounts in text and in new cells or sheets stay at the masked scale while names are opened, with no warning.
Repro: http://localhost:8103/ (browser locale tr-TR) · 1280x900 · Word: 1. "Tablo yapıştır", paste, "Tablo yap": `Operasyon|Tutar|Tarih / Mavi Köprü|850000|02.03.2026 / Demir Yol|1000|16.03.2026`. 2. Click A, B, C; set "Sayı katsayısı" to 2, "Uygula". 3. "Yanıt dosyasını aç" <calisma>/sirdas/P/in/ai.docx. Excel: 1. "Dosya aç" <calisma>/sirdas/P/in/gidis.xlsx, click A, B, C; set "Sayı katsayısı" to 2, "Uygula". 2. "Yanıt dosyasını aç" <calisma>/sirdas/P/in/ai_yanit.xlsx. Second example: open <calisma>/sirdas/F/maliyet.xlsx, click A, B, set the factor to 0,5557, "Uygula", then open the answer <calisma>/sirdas/F/cevap.docx; or <calisma>/sirdas/F/n2_ai.xlsx (made with factor 0,7308).
Look for: ai.docx: download reads "Mavi Köprü toplam 1.700.000 TL" (real 850.000); message only "3 yer geri açıldı. İndirme başlatıldı." ai_yanit.xlsx, sheet Özet: "Toplam tutar 1702090" (real 851045), "Mavi Köprü en yüksek: 1.700.000 TL", date 2025-06-16 unshifted; sheet Veri is correct; message "12 hücre geri açıldı". cevap.docx: "Kuzey Hattı ve Mavi Köprü toplamı 26.813 TL." (true total 48.250).
Fix: Apply the same number handling as for pasted text, or list and mark the figures that were not converted ("N sayı maskeli kaldı"); ask per new column "scaled amount?".
Source: P C20, P C21, F C8

### M17 · [Blocker] · Daily user
Claim: Scaled numbers from 1900 to 2099 (round ones too) are never converted back in a pasted answer, so a real name stands next to the fake amount.
Repro: http://localhost:8103/ (browser locale tr-TR) · 1280x900 · 1. "Tablo yapıştır", paste, "Tablo yap": `Operasyon|Tutar / Mavi Köprü|1000 / Demir Yol|45`. 2. Click A and B. Set "Sayı katsayısı" to 2, "Uygula". 3. Paste "[OPERASYON_1] 2000 TL, 2050 TL" in the answer.
Look for: Result "Mavi Köprü 2000 TL" (real 1000); 2000 is not underlined, so it cannot be clicked; no warning.
Fix: Treat a number as a year only without a currency and when it equals no masked value; keep it clickable and warn.
Source: P C17

### M18 · [Blocker] · Daily user
Claim: Scaled numbers below 100 (one and two digits) are left as fake values in the restored answer, next to restored ones, without a warning.
Repro: http://localhost:8103/ (browser locale tr-TR) · 1280x900 · 1. "Tablo yapıştır", paste, "Tablo yap": `Operasyon|Tutar / Demir Yol|45 / Mavi Köprü|850`. 2. Click A and B. Set "Sayı katsayısı" to 2, "Uygula". 3. "Bu sayfayı kopyala", paste the copy as the answer.
Look for: "Demir Yol 90" (real 45), while 1700 becomes 850; the status only says "1 sayı geri çevrildi".
Fix: When the number equals a value the app itself produced, convert it whatever its size (restore a pasted table by column); list unconverted numbers beside the count.
Source: P C18, F C14

### M19 · [Blocker] · Decision-maker / daily user
Claim: Amounts written as millions or thousands (milyon, bin, M, K) or with comma thousands are not converted back while neighbours are, and nothing warns.
Repro: http://localhost:8103/ (browser locale tr-TR) · 1280x900 · 1. "Tablo yapıştır", paste, "Tablo yap": `Operasyon|Tutar / Mavi Köprü|850000 / Demir Yol|1250000`. 2. Click A and B. Set "Sayı katsayısı" to 2, "Uygula". 3. Paste as the answer "Toplam 4,2 milyon TL", then "4.2M TL", then "26813 TL, 26,813 TL, 26.8K, 26.8 bin TL, 1,2 milyon TL".
Look for: "4,2 milyon TL" unchanged (real 2,1 milyon); status "0 etiket çevrildi"; 4,2 is only faintly underlined with aria-pressed=false. In the last text only "26813 TL" changes; "26,813 TL", "26.8K", "26.8 bin TL" and "1,2 milyon TL" stay, and the status gives only the converted count.
Fix: Convert numbers followed by milyon/mn/M/million/bin/k and comma thousands; show the number of amounts left unconverted.
Source: P C19, F C16

### M20 · [Blocker] · Daily user
Claim: Range labels are divided by the number factor on restore.
Repro: http://localhost:8103/ (browser locale tr-TR) · 1280x900 · 1. "Tablo yapıştır", paste, "Tablo yap": `Ad|Maaş|Puan / Ali|45250|7 / Efe|1250000|100`. 2. Click B, set Aralığa çevir; click C (ölçekle); set "Sayı katsayısı" to 2, "Uygula". 3. "Bu sayfayı kopyala", paste as the answer.
Look for: "0–200 bin" style range comes back halved (compare the two texts), although ranges were never scaled.
Fix: Skip text that equals a range the app produced.
Source: P C24

### M21 · [Blocker] · Daily user
Claim: US-style dates in an English answer are not shifted back and nothing warns.
Repro: http://localhost:8103/en/ (browser locale en-US) · 1280x900 · 1. "Paste table", paste, "Make table": `Operation|Date / Blue Bridge|2026-03-02`. 2. Click A and B. 3. Paste as the answer "[OPERATION_1] starts June 16, 2025; 06/16/2025; 2025/06/16; 16 June 2025".
Look for: Only "16 June 2025" changes; "June 16, 2025", "06/16/2025" and "2025/06/16" stay masked next to the real name.
Fix: Recognise Month D, YYYY, MM/DD/YYYY and YYYY/MM/DD; warn on unshifted dates.
Source: P C25

### M22 · [Blocker] · Daily user / Office formats expert
Claim: The Excel export adds 24 hours to every duration cell, even in a column the user did not select (30:00 becomes 54:00).
Repro: http://localhost:8103/ (browser locale tr-TR) · 1280x900 · 1. "Dosya aç" <calisma>/sirdas/F/maliyet.xlsx (column E "Süre (saat)", format [h]:mm, values 30:00, 8:15, 60:00). 2. Click only A and B. 3. "Excel'e aktar" and open the file. 4. Optional: also click E; its action is preset to Tarihi kaydır.
Look for: Preview shows 01.01.1900, 31.12.1899, 02.01.1900 for the durations; the exported file reads 54:00, 32:15, 84:00 (serial 1.25 becomes 2.25).
Fix: Detect [h]:mm / h:mm formats and serials below 60 as duration or time, show them as such, never offer date shift, and correct the 1900 leap-day offset.
Source: F C5

### M23 · [Blocker] · Daily user
Claim: A numeric customer-code column is preset to "Katsayıyla ölçekle", so codes become other numbers, two codes can collapse into one, and the restore returns the wrong customer.
Repro: http://localhost:8103/ (browser locale tr-TR) · 1280x900 · 1. "Tablo yapıştır", paste, "Tablo yap": `Müşteri No|Tutar / 1001|5000 / 1002|6000 / 1003|7000 / 1004|8000`. 2. Click A and B; set "Sayı katsayısı" to 0,7176, "Uygula". 3. "Bu sayfayı kopyala" and paste it into step 3.
Look for: Action for "Müşteri No" is Katsayıyla ölçekle; rows 4 and 5 both read 720, and the restored text reads 1001, 1002, 1003, 1003.
Fix: Preset Etiketle for integer columns whose header contains No, Kod, ID or whose values are unique codes; warn if scaling makes distinct values equal.
Source: F C6

### M24 · [Major] · Daily user
Claim: Hyperlink targets keep the hidden name although the app says link addresses were cleaned.
Repro: http://localhost:8103/ (browser locale tr-TR) · 1280x900 · 1. "Dosya aç" <calisma>/sirdas/P/in/zengin.docx. 2. Select "Zümrüt Konak", "Seçimi maskele". 3. "Word indir". 4. Unzip, read word/_rels/document.xml.rels. Same with <calisma>/sirdas/P/in/zengin.pptx ("PowerPoint indir", slide1.xml.rels).
Look for: Message "Temizlenenler: … bağlantı adresleri"; Target="https://ornek.local/Zumrut%20Konak?x=[PROJE_1]"; pptx Target "https://ornek.local/Zumrut-Konak".
Fix: Replace every external link target with a neutral address, as the Excel export does.
Source: P C11

### M25 · [Major] · Daily user / data protection
Claim: XML comments and processing instructions (and a value split by inline tags) keep the hidden value and the check says nothing is open.
Repro: http://localhost:8103/ (browser locale tr-TR) · 1280x900 · 1. Tab "Alanlar", open <calisma>/sirdas/P/in/v.xml. 2. Tick kok/operasyon. 3. "XML indir". Second file: <calisma>/sirdas/F/v.xml, tick Invoice/Name and Invoice/Name/@ad, "XML indir".
Look for: First file still has "<!-- Mavi Köprü yorumu -->", "<?pi Mavi Köprü?>" and "Mavi <i>Köprü</i>"; second file line 2 is still "<!-- Yıldırım İnşaat dosyası -->"; "Açık kalan gizli değer bulunmadı."
Fix: Run the same replacement on comments and processing instructions or drop them; check the final text as a whole.
Source: P C12, F C28

### M26 · [Major] · Daily user
Claim: A label made from the column header contains the hidden value when the header equals a hidden cell value.
Repro: http://localhost:8103/ (browser locale tr-TR) · 1280x900 · 1. "Dosya aç" <calisma>/sirdas/P/in/x_table.xlsx (header A1 and cell A2 are both "Zümrüt Konak"). 2. Click column A. 3. "Excel'e aktar", unzip and read xl/sharedStrings.xml.
Look for: Header is masked, but the tag itself is "[ZUMRUT_KONAK_1]".
Fix: When a header gets masked by spreading, switch the label to SUTUN_A as already done for a clicked header.
Source: P C13

### M27 · [Major] · Data protection
Claim: A selected customer name written without its legal suffix, or typed in lower case without it, stays open and the green banner still appears.
Repro: http://localhost:8103/ (browser locale tr-TR) · 1280x900 · 1. "Dosya aç" <calisma>/sirdas/F/calc/satis.xlsx. 2. Click B (Müşteri). 3. Read column J rows 3 and 4 and step 2.
Look for: "ağaoğlu tekstil arandı" and "yıldırım inşaat tahsilat bekliyor" remain, although B holds "Ağaoğlu Tekstil Ltd. Şti." and "Yıldırım İnşaat A.Ş."
Fix: Also match the name without A.Ş./Ltd. Şti./San. Tic. and list first-word matches under "Senin doğrulaman gerekenler".
Source: F C18

### M28 · [Major] · Data protection
Claim: Two-letter values in a hidden column are not hidden elsewhere and this is not reported.
Repro: http://localhost:8103/ (browser locale tr-TR) · 1280x900 · 1. "Tablo yapıştır", paste, "Tablo yap": `Müşteri|Not / Er|Er geldi / Ay|Ay hesabı kapandı / Koç|Koç’un siparişi`. 2. Click A.
Look for: A2 = [MUSTERI_1] but B2 still "Er geldi"; "Koç" is replaced; banner is green.
Fix: Report "2 harfli değerler başka hücrede aranmadı: Er, Ay" with a button to hide them.
Source: F C19

### M29 · [Major] · Daily user / data protection
Claim: Hidden rows and columns of an Excel sheet are sent without any notice; only hidden sheets are announced.
Repro: http://localhost:8103/ (browser locale tr-TR) · 1280x900 · 1. "Dosya aç" <calisma>/sirdas/P/in/m_hidrow.xlsx (row 3 and column B hidden). 2. Click A. 3. Read step 2, "Excel'e aktar". Second file: <calisma>/sirdas/F/calc/satis.xlsx (column G Birim Maliyet hidden), click A only, read step 2.
Look for: No text about hidden rows/columns; column B (412345, 100, 50) is in the export and still hidden there. Second file: step 2 names the hidden sheet "Maliyet Gizli" but not hidden column G; its header on screen has no GİZLİ mark; its costs are in the export.
Fix: Mark hidden columns and rows with the GİZLİ badge and list them in step 2 ("Excel'de gizli 1 satır, 1 sütun da gidiyor") with a button to remove them.
Source: P C14, F C34

### M30 · [Major] · Daily user / data protection
Claim: Text mode leaves a lower-case repeat of an automatically masked person visible, does not list it, and shows the green banner.
Repro: http://localhost:8103/ (browser locale tr-TR) · 1280x900 · Tab "Metin", automatic finding on, type "Ayşe Yılmaz geldi. ayşe yılmaz toplantıda." Then "Mehmet Öztürk aradı. Sonra mehmet öztürk geldi." Read the output, step 2 and the list "Bunlar maskelenmedi".
Look for: [AD_1] for the first mention, "ayşe yılmaz" / "mehmet öztürk" stay and are not listed; "Açık kalan gizli değer bulunmadı."
Fix: Spread automatically found names without regard to case, with Turkish i/ı rules.
Source: P C15, F C20

### M31 · [Major] · Daily user (Turkish and English)
Claim: International phone numbers (+country code) are neither detected nor listed as not masked.
Repro: (a) http://localhost:8103/en/ (browser locale en-US) · 1280x900 · Tab "Text", type "Dear John Smith, call Sarah Cole at +1 415 555 0100 about the invoice." (b) http://localhost:8103/ (browser locale tr-TR) · 1280x900 · Tab "Metin", automatic finding on, type "Ayşe Yılmaz geldi. +1 415 555 2671".
Look for: The phone number stays open although the Phone type is on; the English list "These are not masked" shows only "Dear John Smith" and "Sarah Cole"; the Turkish list "Bunlar maskelenmedi" does not name it.
Fix: Detect + country-code numbers and list them at least as suspicious; state on the English page that detection is tuned for Türkiye.
Source: P C15, F C56

### M32 · [Major] · Data protection
Claim: Short service phone numbers, IPv6 addresses and birth dates that the automatic finder misses are not listed as suspicious either.
Repro: http://localhost:8103/ (browser locale tr-TR) · 1280x900 · 1. Tab "Metin", automatic finding on. 2. Type "Doğum 14.03.1985, çağrı 444 0 333, IP 2001:db8::1."
Look for: All three stay open and none appears in the amber list "Bunlar maskelenmedi"; the Tarih type is off by default.
Fix: List dates near "doğum" and these patterns as suspicious even when the type is off.
Source: F C23

### M33 · [Major] · Daily user
Claim: With the Para tutarı and Tarih types switched on, "45 bin TL", "USD 1,200.00" and "14/03/26" still go out.
Repro: http://localhost:8103/ (browser locale tr-TR) · 1280x900 · 1. Tab "Metin", switch on Tarih and Para tutarı. 2. Paste the content of <calisma>/sirdas/F/t1.txt.
Look for: Output keeps "45 bin TL", "USD 1,200.00", "14/03/26", while "1.250.000,50 TL" is tagged.
Fix: Support bin/milyon, a leading currency code and two-digit years, or list them as suspicious.
Source: F C24

### M34 · [Major] · Data protection
Claim: The "Maskele" button in the check list does nothing when the digits are attached to a letter, such as a passport number.
Repro: http://localhost:8103/ (browser locale tr-TR) · 1280x900 · 1. Tab "Metin", automatic finding on. 2. Type "Pasaport U12345678 aktif." 3. In the amber list click "Maskele" beside 12345678.
Look for: The output stays "Pasaport U12345678 aktif." and the same row remains in the list, with no message.
Fix: List the whole token "U12345678" and mask exactly that; confirm the result.
Source: F C21

### M35 · [Major] · Daily user
Claim: Address detection swallows the words that follow, deleting amounts and labels from the text that is sent.
Repro: http://localhost:8103/ (browser locale tr-TR) · 1280x900 · 1. Tab "Metin", automatic finding on. 2. Type "Adres: Zümrütevler Mah. Maliyet 1250 TL oldu." 3. Replace with two lines: "Adres: Atatürk Mah. Cumhuriyet Cad. No: 12 D:5 Kadıköy/İstanbul" and "Plaka: 34 ABC 123".
Look for: First: "Adres: [ADRES_1] oldu."; second: "[ADRES_1]: [PLAKA_1]" style output (the word Plaka and the line break are gone; the ledger value for ADRES_1 ends in "Plaka").
Fix: Stop the address at a sentence end, a line break or a word that is not an address part.
Source: F C22

### M36 · [Major] · Daily user / Office formats expert
Claim: Word bookmark names and content-control titles/tags, and PowerPoint slide names, keep the hidden name in the download.
Repro: http://localhost:8103/ (browser locale tr-TR) · 1280x900 · 1. "Dosya aç" <calisma>/sirdas/F/zumrut.docx, select "Zümrüt Projesi", "Seçimi maskele", "Word indir", unzip, search word/document.xml. 2. The same with "Zümrüt Konak" in <calisma>/sirdas/P/in/zengin.docx and <calisma>/sirdas/P/in/zengin.pptx ("PowerPoint indir", slide xml).
Look for: zumrut.docx: <w:alias w:val="Zümrüt Projesi alanı"/>, <w:tag w:val="Zümrüt Projesi"/>, <w:bookmarkStart w:name="Zümrüt_Projesi"/> remain. zengin.docx: w:bookmarkStart w:name="Zumrut_Konak"; zengin.pptx: <p:cSld name="Zümrüt Konak">.
Fix: Mask or drop w:alias, w:tag, bookmark names and slide names together with the shape names.
Source: P C16, F C26

### M37 · [Major] · Daily user
Claim: If the masked text is copied with the mouse and Ctrl+C instead of the button, the next text reuses the same label and the earlier answer is restored with another person's name.
Repro: http://localhost:8103/ (browser locale tr-TR) · 1280x900 · 1. Tab "Metin", type "Mehmet Kara borcunu ödedi." 2. Select the preview, Ctrl+C. 3. Replace the source with "Ali Sezer geldi." 4. Paste "[AD_1] borcunu ödedi, teşekkürler." as the answer.
Look for: "Ali Sezer borcunu ödedi, teşekkürler."; ledger shows only [AD_1] = Ali Sezer.
Fix: Listen to the copy event on preview and grid, or never reuse a label within a session.
Source: P C31

### M38 · [Major] · Daily user
Claim: Loading a saved key renumbers labels of a table that has already been sent, without any warning.
Repro: http://localhost:8103/ (browser locale tr-TR) · 1280x900 · 1. "Dosya aç" <calisma>/sirdas/F/op2.csv, click A, B, C (Başka Saha = [OPERASYON_1]) and "Bu sayfayı kopyala". 2. Load key <calisma>/sirdas/F/key_op.json (password 12345678). 3. Paste an answer that mentions [OPERASYON_1].
Look for: After loading, Başka Saha is [OPERASYON_3] and [OPERASYON_1] opens as "Gizli Liman"; the number factor changes as well; status only "4 anahtar yüklendi."
Fix: Warn "Bu oturumda üretilen etiketler değişecek" and ask before merging; keep the old mapping for this session.
Source: F C32

### M39 · [Major] · Daily user
Claim: Reloading the page after the masked data was copied deletes the key without any warning.
Repro: http://localhost:8103/ (browser locale tr-TR) · 1280x900 · 1. "Tablo yapıştır", paste, "Tablo yap": `Operasyon / Mavi Köprü`. 2. Click A, "Bu sayfayı kopyala". 3. Press F5 (after real clicks).
Look for: No browser leave dialog; the page shows the sample again and the labels are gone, so the answer can no longer be restored.
Fix: Add a beforeunload prompt while an unsaved key exists, and a "key not saved" reminder next to the copy button.
Source: P C34, F C33

### M40 · [Major] · Daily user
Claim: Switching TR/EN throws away the table and the key without asking.
Repro: http://localhost:8103/en/ (browser locale en-US) · 1280x900 · 1. "Paste table", paste, "Make table": `Client|Cost / Blue Bridge|1200 / Iron Road|900`. 2. Click A, "Copy this sheet", click "TR".
Look for: URL becomes /?lang=tr, the sample table is loaded, own data and labels are gone.
Fix: Keep state across the switch or confirm first.
Source: P C35

### M41 · [Major] · Daily user
Claim: Numbers that were never scaled (phone numbers, IBAN parts, codes, quantities) are divided by the factor when an answer is pasted, because every number with three or more digits is converted by default.
Repro: http://localhost:8103/ (browser locale tr-TR) · 1280x900 · 1. "Tablo yapıştır", paste, "Tablo yap": `Operasyon|Tutar / Mavi Köprü|850000 / Demir Yol|1250000`. 2. Click A and B. Set "Sayı katsayısı" to 2, "Uygula". 3. Paste as the answer "Tel 0532 123 45 67 · IBAN TR33 0006 1005 · satır 1200 · 10.000 adet".
Look for: "Tel 266 61.5 45 67", "TR33 0006 502.5", "satır 600", "10.000 adet" halved to about 5.000 adet.
Fix: Convert by default only numbers with a currency mark or that match sent or derivable values; leave numbers with a leading zero, phone/IBAN patterns and units such as adet untouched.
Source: P C28, F C15

### M42 · [Major] · Daily user
Claim: Amounts grouped with spaces are converted piece by piece into a wrong number.
Repro: http://localhost:8103/ (browser locale tr-TR) · 1280x900 · 1. "Tablo yapıştır", paste, "Tablo yap": `Operasyon|Tutar / Mavi Köprü|850000 / Demir Yol|1250000`. 2. Click A and B. Set "Sayı katsayısı" to 2, "Uygula". 3. Paste "1 700 000 TL" as the answer.
Look for: "1 350 000 TL" instead of 850 000.
Fix: Join groups separated by space, NBSP or thin space.
Source: P C27

### M43 · [Major] · Daily user
Claim: Amounts glued to the currency are not recognised and cannot be clicked.
Repro: http://localhost:8103/ (browser locale tr-TR) · 1280x900 · 1. "Tablo yapıştır", paste, "Tablo yap": `Operasyon|Tutar / Mavi Köprü|850000 / Demir Yol|1250000`. 2. Click A and B. Set "Sayı katsayısı" to 2, "Uygula". 3. Paste "1.700.000TL ve TL1.700.000" as the answer.
Look for: Both stay 1.700.000; status "0 etiket çevrildi".
Fix: Allow TL/USD/EUR directly before or after the number.
Source: P C29

### M44 · [Major] · Daily user
Claim: A date range is restored half-way and becomes impossible.
Repro: http://localhost:8103/ (browser locale tr-TR) · 1280x900 · 1. "Tablo yapıştır", paste, "Tablo yap": `Operasyon|Tarih / Mavi Köprü|02.03.2026`. 2. Click A and B. 3. Paste "16–30 Haziran 2025" as the answer.
Look for: The end moves, the start day stays, e.g. "16–13 Nisan 2026".
Fix: Parse "d–d Month yyyy" as two dates.
Source: P C26

### M45 · [Major] · Daily user
Claim: Common AI rewrites of a label (space, hyphen, no separator, lists, Turkish letters) are left unresolved, and without the "not in the key" warning.
Repro: http://localhost:8103/ (browser locale tr-TR) · 1280x900 · (a) 1. "Tablo yapıştır", paste, "Tablo yap": `Operasyon / Mavi Köprü / Demir Yol`, click A. 2. Paste one by one as the answer: "[OPERASYON 1]", "[OPERASYON-1]", "[OPERASYON1]", "[OPERASYON_1, OPERASYON_2]", "[OPERASYON_1/2]". (b) 1. "Tablo yapıştır", paste, "Tablo yap": `Müşteri / Ali / Can`, click A. 2. Paste "[MUSTERİ_2] ve [Müşteri_2] ve [MUSTERI 2] ve [MUSTERI_99]".
Look for: (a) Unchanged; the fourth gives "[OPERASYON_1, Demir Yol]" and "1 etiket çevrildi"; no yellow warning for any. (b) The first three stay as typed; only [MUSTERI_99] is listed in the warning.
Fix: Normalise İ/I, ü/u, ş/s, space, hyphen and missing separator when matching labels; resolve lists; warn for any bracketed leftover that looks like a label.
Source: P C30, F C50

### M46 · [Major] · Daily user
Claim: Formulas in an AI Excel answer keep the labels and masked constants, so they break after restore.
Repro: http://localhost:8103/ (browser locale tr-TR) · 1280x900 · 1. "Dosya aç" <calisma>/sirdas/P/in/gidis.xlsx, click A, B, C; set "Sayı katsayısı" to 2, "Uygula". 2. "Yanıt dosyasını aç" <calisma>/sirdas/P/in/ai_yanit.xlsx. 3. Open the download, sheet Özet row 9.
Look for: =IF(Veri!A2="[OPERASYON_1]",1700000,0) and =VLOOKUP("[OPERASYON_2]",…) unchanged while Veri!A2 is now "Mavi Köprü": they give 0 and #N/A.
Fix: Swap labels inside formula strings; report formulas with constants.
Source: P C32

### M47 · [Major] · Daily user / Office formats expert
Claim: Formulas the AI adds that refer to the masked sheet name break after restoring, because the sheet is renamed back but formulas are not.
Repro: http://localhost:8103/ (browser locale tr-TR) · 1280x900 · 1. "Dosya aç" <calisma>/sirdas/F/maliyet.xlsx, click A, B, with "Sayfa adlarını gizle" on (default), "Excel'e aktar". 2. In the download add a sheet with =SUM('Sayfa 1'!B2:B4) and save. 3. "Yanıt dosyasını aç" that file and open the result.
Look for: Formula still says 'Sayfa 1'!B2:B4 while the sheet is now called Maliyet; LibreOffice shows #NAME?, Excel a missing reference.
Fix: Rewrite sheet names in formulas, defined names and chart references when renaming back.
Source: F C9

### M48 · [Major] · First-time visitor / manager
Claim: After loading own data, the sample answer stays in step 3 without its ÖRNEK badge, is mixed with the user's real key and triggers the warning about labels the AI "invented".
Repro: http://localhost:8103/ (browser locale tr-TR) · 1280x900 · 1. "Tablo yapıştır", paste, "Tablo yap": `Operasyon|Tutar / Mavi Köprü|5 / Demir Yol|6`. 2. Click A and B; look at step 3 without touching it. Also: "Dosya aç" <calisma>/sirdas/F/calc/satis.xlsx, click A, scroll to step 3.
Look for: Answer box still holds "En yüksek maliyet … [OPERASYON_3]…[SORUMLU_1]"; ÖRNEK badge gone; own names beside sample figures; warning "Yanıtta anahtarda bulunmayan etiketler var. Yapay zekâ bunları kendisi üretmiş olabilir".
Fix: Empty the answer box when own data is loaded.
Source: P C37, F C30

### M49 · [Major] · Daily user
Claim: "Maskeleme" in the ledger leaves a value open in a column still marked as tagged, and selecting the column again does not hide it.
Repro: http://localhost:8103/ (browser locale tr-TR) · 1280x900 · 1. "Tablo yapıştır", paste, "Tablo yap": `Operasyon / Kuzey / Mavi Köprü`, click A. 2. In the ledger press "Maskeleme" on Mavi Köprü. 3. Click A twice.
Look for: Grid row 3 stays "Mavi Köprü" while column A is selected with action Etiketle.
Fix: Show "1 değer açık bırakıldı" on the column row and let a new selection reset it.
Source: P C38

### M50 · [Major] · Daily user / Office formats expert
Claim: Excel files with certain charts or tables (e.g. made with openpyxl) cannot be exported with formatting, and the message blames the internet connection.
Repro: http://localhost:8103/ (browser locale tr-TR) · 1280x900 · 1. "Dosya aç" <calisma>/sirdas/P/in/m_chart.xlsx, click A (repeat with <calisma>/sirdas/P/in/m_table.xlsx, and with <calisma>/sirdas/F/bis/chart.xlsx, click B). 2. "Excel'e aktar" with "Biçimi koru" ticked (default). 3. Untick "Biçimi koru", export again. Control: <calisma>/sirdas/P/in/m_table_rel.xlsx.
Look for: No download; "Okuma aracı yüklenemedi. İnternet bağlantını kontrol et." Works after unticking "Biçimi koru"; m_table_rel.xlsx exports.
Fix: Catch the workbook error, fall back to the plain export and say "Grafik okunamadı, biçimsiz aktarıldı"; do not mention the internet.
Source: P C39, F C10

### M51 · [Major] · Daily user / Office formats expert / manager
Claim: Charts and text boxes disappear from the exported Excel although the app says "Biçim korundu" and lists nothing removed.
Repro: http://localhost:8103/ (browser locale tr-TR) · 1280x900 · Open <calisma>/sirdas/P/in/x_chart.xlsx, then <calisma>/sirdas/P/in/x_textbox.xlsx; click A and B; "Excel'e aktar"; unzip. Also <calisma>/sirdas/F/grafik.xlsx (one column chart), click A, "Excel'e aktar".
Look for: Output has no xl/charts or xl/drawings; message "İndirme başlatıldı. Biçim korundu." without "Temizlenenler: 1 grafik".
Fix: Keep charts with masked labels, or count charts and text boxes in the removed list and warn in step 2 before export.
Source: P C40, F C11

### M52 · [Major] · Daily user
Claim: Masking a number in PowerPoint writes a label into the chart's numeric data.
Repro: http://localhost:8103/ (browser locale tr-TR) · 1280x900 · 1. "Dosya aç" <calisma>/sirdas/P/in/zengin.pptx. 2. Select "412345", "Seçimi maskele", "PowerPoint indir". 3. Unzip, read ppt/charts/chart*.xml.
Look for: <c:numCache>…<c:v>[TUTAR_1]</c:v>: the bar has no numeric value; the embedded workbook is also emptied.
Fix: Use a scaled number in charts or drop the point and say so.
Source: P C41

### M53 · [Major] · Daily user
Claim: Long whole numbers in JSON lose their last digits as soon as the file is opened, even when the field is not selected.
Repro: http://localhost:8103/ (browser locale tr-TR) · 1280x900 · 1. Tab "Alanlar", "Dosya aç" <calisma>/sirdas/F/v.json (also <calisma>/sirdas/P/in/v.json, or paste {"id":12345678901234567890,"ad":"X"}). 2. Look at the field "buyuk" (or "id"). 3. "JSON indir".
Look for: 12345678901234567890 becomes 12345678901234567000 on screen, in the download and in the restored file; no message.
Fix: Keep number literals as text when parsing and writing JSON; change only the selected fields.
Source: P C42, F C29

### M54 · [Major] · Daily user
Claim: CSV files saved by Turkish Excel (Windows-1254) are read with broken letters and no warning.
Repro: http://localhost:8103/ (browser locale tr-TR) · 1280x900 · "Dosya aç" <calisma>/sirdas/P/in/a1254.csv; then <calisma>/sirdas/F/t.csv (semicolon separated, cp1254). Control with the same data in UTF-8: <calisma>/sirdas/F/t8.csv.
Look for: First cell "�i�li; I��k" instead of "Şişli; Işık", message "4 satır yüklendi"; second file header "M��teri", cells "I��k G�da", "�pek �eker", status "1 sayfa, 8 satır yüklendi."
Fix: If UTF-8 decoding fails or yields U+FFFD, decode as windows-1254, and offer an encoding choice.
Source: P C43, F C12

### M55 · [Major] · Office formats expert / daily user
Claim: Numbers and dates from a CSV or pasted table are exported to Excel as text, so the receiving side cannot sum them.
Repro: http://localhost:8103/ (browser locale tr-TR) · 1280x900 · 1. "Tablo yapıştır", paste, "Tablo yap": `Operasyon|Maliyet|Not / Kuzey Hattı|45250|Fatura 45.250 TL geldi / Mavi Köprü|3000|3000 TL ödendi / Demir Yol|90|-`. 2. Click A and B. 3. "Excel'e aktar", open the file, type =SUM(B2:B4).
Look for: Cells B2:B4 hold strings (e.g. "18901", "1253", "38"); SUM gives 0.
Fix: Write recognised numbers and dates as numeric cells with a Turkish number format.
Source: F C13

### M56 · [Major] · Daily user / domain expert
Claim: Percent columns are scaled with the money factor by default, so an 18.5% margin is sent as 13.5% or 43.6%.
Repro: http://localhost:8103/ (browser locale tr-TR) · 1280x900 · 1. "Dosya aç" <calisma>/sirdas/F/maliyet.xlsx. 2. Click C (Marj, format 0.0%). 3. "Excel'e aktar", read C2.
Look for: Action preset "Katsayıyla ölçekle"; exported C2 = 0.185 x factor (e.g. 0.1352 shown as 13.5%), while the help text claims "Toplam, ortalama ve oranlar doğru kalır".
Fix: For % formatted columns preset "leave" or "range" and warn that scaling a ratio breaks it.
Source: F C17

### M57 · [Major] · Daily user (English)
Claim: On the English page a date column in US format is not shifted but tagged, or is read day-first.
Repro: http://localhost:8103/en/ (browser locale en-US) · 1280x900 · 1. "Paste table", paste, "Make table": `Client|Start / A|03/04/2026 / B|12/31/2026`, click B. 2. Repeat with `Client|Start / A|05/04/2026 / B|01/02/2026`. 3. Repeat with `Customer|Date / Acme Ltd|03/14/2026 / Bolt Inc|12/01/2026`.
Look for: First: [START_1], [START_2]. Second: shifted as 5 April (seen result "22/11/2026", a date that does not exist in US format); no question about the order. Third: action preset is Tag, cells [DATE_1], [DATE_2].
Fix: On the English page detect MM/DD/YYYY when any second part exceeds 12, otherwise ask once for the order.
Source: P C46, F C57

### M58 · [Major] · First-time visitor / designer / manager
Claim: The summary of what will be sent cuts its sentences at desktop width, including the warnings about open headers and personal data, and leaves the right third or more of the card empty.
Repro: http://localhost:8103/ (browser locale tr-TR) · 1280x900 · 1. "Tablo yapıştır", paste, "Tablo yap": `Client|Cost|Start|Note / Blue Bridge|1234567|02.03.2026|x`; click A, B, C; look at "GÖNDERİLECEK DOSYANIN ÖZETİ". 2. At 1366x850: "Dosya aç" <calisma>/sirdas/F/calc/satis.xlsx, click A–E, same box.
Look for: List wider than its 229 px column (242 px; 288 px for satis.xlsx): "Sütun başlıkları açık gidiyor: Client" then cut, "Cost" not readable; "serbest me", "açık giden kişisel veri var (IBAN 1)" clipped; at 1366 px three groups use 687 of 1146 px.
Fix: Let the three columns fill the card equally and wrap (min-width:0).
Source: P C48, F C36

### M59 · [Major] · Designer
Claim: With a hidden sheet in the workbook the sheet tab bar grows to 300 px and the hidden sheet tab takes almost the full width.
Repro: http://localhost:8103/ (browser locale tr-TR) · 1366x850 · At 1366x850: 1. "Dosya aç" <calisma>/sirdas/F/calc/satis.xlsx. 2. Look between the Şablon row and the grid.
Look for: #sheetTabs height 301 px; the "Maliyet Gizli" button is 992×300 px and has a resize handle; normal tabs are 102 px and 52 px wide.
Fix: Rename the clashing class on the tab (it picks up the output-box style); keep the bar about 40 px high.
Source: F C35

### M60 · [Major] · Accessibility user
Claim: Keyboard focus is lost after every column toggle and after changing a column action.
Repro: http://localhost:8103/ (browser locale tr-TR) · 1280x900 · Fresh page. Tab to column button B, press Enter; check document.activeElement. Same with the action list.
Look for: activeElement is BODY, so the next Tab starts at the top of the page.
Fix: Return focus to the same button or list after redraw.
Source: P C49

### M61 · [Minor] · Accessibility user
Claim: Keyboard users must pass every cell of the table before reaching the column actions and the copy button.
Repro: http://localhost:8103/ (browser locale tr-TR) · 1280x900 · Fresh page with the sample. 1. Press Tab from the top and count stops in the grid before act-0-0. 2. At 1366x850 focus "Tablo yapıştır" and press Tab until "Bu sayfayı kopyala" has focus.
Look for: 55 stops in the grid (7 letters, 6 rows, 42 cells); 79 presses to the copy button; every grid cell has tabindex 0; no skip link.
Fix: One tab stop per grid with arrow-key movement.
Source: P C50, F C60

### M62 · [Minor] · Accessibility user
Claim: The Tablo / Metin / Alanlar tabs do not react to arrow keys although they are marked up as tabs.
Repro: http://localhost:8103/ (browser locale tr-TR) · 1280x900 · 1. Focus "Tablo" with Tab. 2. Press →.
Look for: Focus stays on tabTable, Metin is not selected; all four role=tab elements have tabindex 0.
Fix: Add arrow-key movement and roving tabindex, or use plain buttons.
Source: F C59

### M63 · [Minor] · Daily user
Claim: Scaling rounds numbers, so restored values and totals do not match the original.
Repro: http://localhost:8103/ (browser locale tr-TR) · 1280x900 · 1. "Tablo yapıştır", paste, "Tablo yap": `Müşteri No|Tutar / 1001|5000 / 1002|6000 / 1003|7000 / 1004|8000`. 2. Click B only; set "Sayı katsayısı" to 0,7176, "Uygula". 3. "Bu sayfayı kopyala", paste into step 3. Also "Dosya aç" <calisma>/sirdas/F/t8.csv (column Tutar has "1,5 milyon"), click B, copy, paste back.
Look for: 6000 comes back as 6001; "1,5 milyon" is sent rounded to one decimal (e.g. "1,0 milyon") and stays so after restoring.
Fix: Keep at least two decimals when scaling, and restore exact originals from the key when the sent value matches.
Source: F C45

### M64 · [Minor] · Daily user
Claim: The time part is lost when an ISO date-time cell is shifted.
Repro: http://localhost:8103/ (browser locale tr-TR) · 1280x900 · 1. "Tablo yapıştır", paste, "Tablo yap": `Proje|Tarih / A|2026-03-02T10:00 / B|2026-03-16T09:30 / C|2026-04-01`. 2. Click B. 3. "Bu sayfayı kopyala", paste as the answer.
Look for: Cells become plain dates; the restored value has no 10:00.
Fix: Shift the date and keep the time text.
Source: P C45

### M65 · [Minor] · Turkish formats expert / daily user
Claim: In a date column set to shift, two-digit years and dd.mm.yyyy dates with a time are tagged instead of shifted.
Repro: http://localhost:8103/ (browser locale tr-TR) · 1280x900 · "Dosya aç" <calisma>/sirdas/F/t8.csv, click C and D.
Look for: "15.03.26" → [VADE_1], "31.12.2025 14:30" → [TARIH_1], while neighbouring dates are shifted.
Fix: Parse gg.aa.yy and gg.aa.yyyy ss:dd; shift the date and keep the time.
Source: P C45, F C46

### M66 · [Minor] · Daily user
Claim: Excel date cells with a time lose the time on screen and in the copied table.
Repro: http://localhost:8103/ (browser locale tr-TR) · 1280x900 · 1. "Dosya aç" <calisma>/sirdas/F/tipler.xlsx (B2 = 14.03.2026 09:30). 2. Read column B; "Bu sayfayı kopyala".
Look for: Shows 14.03.2026 only; the Excel export keeps 09:30.
Fix: Show and copy the time when the cell format has one.
Source: F C43

### M67 · [Minor] · Daily user
Claim: Numbers from an Excel file are shown and copied with a decimal point and without their format.
Repro: http://localhost:8103/ (browser locale tr-TR) · 1280x900 · 1. "Dosya aç" <calisma>/sirdas/F/calc/satis.xlsx. 2. Read columns G–I. 3. Click G, H, "Bu sayfayı kopyala".
Look for: 1250.75 (Excel shows 1.250,75), 12507.5 for 12.507,50 ₺, 0.1 for 10%; the clipboard has a point decimal such as 6934.158, which Turkish Excel does not read as a decimal number.
Fix: Render and copy numbers with the cell format and Turkish separators.
Source: F C42

### M68 · [Minor] · Daily user
Claim: Formulas whose result is not stored in the file open as empty cells, with no notice.
Repro: http://localhost:8103/ (browser locale tr-TR) · 1280x900 · 1. "Dosya aç" <calisma>/sirdas/F/satis.xlsx (Tutar = F×G, no cached values). 2. Read column H. 3. Click A, "Excel'e aktar", read column H.
Look for: H2:H8 are blank; status "satis.xlsx: 3 sayfa, 14 satır yüklendi."; the exported cells are empty.
Fix: Warn "7 formülün sonucu dosyada yok; Excel’de açıp kaydet".
Source: F C44

### M69 · [Minor] · Turkish formats expert
Claim: Negative amounts in parentheses and percent signs in front are not recognised as numbers.
Repro: http://localhost:8103/ (browser locale tr-TR) · 1280x900 · "Dosya aç" <calisma>/sirdas/F/t8.csv, click F (Kâr), choose Katsayıyla ölçekle.
Look for: "-1.500,25" is scaled but "(2.300,00)" and "%8" become [KAR_2] and [KAR_4]; "12,5%" is scaled.
Fix: Accept accounting parentheses and leading %.
Source: F C47

### M70 · [Minor] · Manager
Claim: Columns listed under "Aynı bırakılanlar" contain cells that were changed.
Repro: http://localhost:8103/ (browser locale tr-TR) · 1280x900 · 1. "Dosya aç" <calisma>/sirdas/F/maliyet.xlsx, click A. 2. Compare step 2 with sheet Özet.
Look for: "Özet › Operasyon" is under Aynı bırakılanlar, but its cells are [OPERASYON_1] and [OPERASYON_4].
Fix: Move a column to "Değiştirilenler" when at least one of its cells was tagged.
Source: F C39

### M71 · [Minor] · Decision-maker / manager
Claim: Columns that are removed are still listed in step 2 as headers that go out.
Repro: http://localhost:8103/ (browser locale tr-TR) · 1280x900 · 1. "Tablo yapıştır", paste, "Tablo yap": `Ad|Bölge / Ali|Ege / Can|Ege`. 2. Click A, set it to "Çıkar (gönderme)"; click B, set it to Grupla. 3. Read step 2 and copy the sheet. Also <calisma>/sirdas/F/t8.csv, B set to "Çıkar (gönderme)".
Look for: "Açık giden başlıklar: Ad, Bölge" while the same step says "Ad: gönderilmiyor" and the copy has no Ad column; for t8.csv "Tutar" is also in "Sütun başlıkları açık gidiyor: …".
Fix: Leave removed columns out of both header lists.
Source: P C53, F C38

### M72 · [Minor] · Daily user
Claim: The "Toplam" row label is tagged as a customer code or operation, so the AI cannot tell that the row is a total.
Repro: http://localhost:8103/ (browser locale tr-TR) · 1280x900 · 1. "Dosya aç" <calisma>/sirdas/F/calc/satis.xlsx, click A. 2. Read row 8 and the header of sheet Özet.
Look for: Row 8 becomes [MUSTERI_KODU_6]; the header "Toplam" of sheet Özet becomes [MUSTERI_KODU_6] too.
Fix: Skip Toplam, Genel Toplam, Ara Toplam and Total when tagging, or ask.
Source: F C40

### M73 · [Minor] · Data protection
Claim: The same phone number written differently gets different labels.
Repro: http://localhost:8103/ (browser locale tr-TR) · 1280x900 · 1. Tab "Metin", automatic finding on. 2. Type "0532 123 45 67, +90 532 123 45 67, 532.123.45.67".
Look for: Separate labels ([TEL_1], [TEL_2], [TEL_4] style), while the ledger text promises "Aynı değer her mesajda aynı etiketi alır".
Fix: Compare phone numbers by their last ten digits.
Source: F C49

### M74 · [Minor] · Daily user
Claim: The suffix check misses wrong suffixes.
Repro: http://localhost:8103/ (browser locale tr-TR) · 1280x900 · 1. "Tablo yapıştır", paste, "Tablo yap": `Operasyon / Mavi Köprü`, click A. 2. Paste as the answer "[OPERASYON_1]'e geldi, [OPERASYON_1]un yolu".
Look for: "Mavi Köprü'e" and "Mavi Köprüun" appear; the list "Bu eklerin ünlü uyumunu kontrol et" does not name them.
Fix: Also check buffer letters ('ye) and suffixes without an apostrophe.
Source: P C33

### M75 · [Minor] · Daily user
Claim: .jsonl is offered in the file picker but rejected.
Repro: http://localhost:8103/ (browser locale tr-TR) · 1280x900 · Tab "Alanlar", "Dosya aç" <calisma>/sirdas/P/in/v.jsonl.
Look for: accept list has ".jsonl"; message "Bu metin geçerli bir JSON ya da XML değil."
Fix: Read line by line or remove .jsonl.
Source: P C44

### M76 · [Minor] · Daily user
Claim: Switching "Kişisel verileri de otomatik bul" off does not undo the columns it selected.
Repro: http://localhost:8103/ (browser locale tr-TR) · 1280x900 · 1. "Dosya aç" <calisma>/sirdas/F/calc/satis.xlsx. 2. Tick the box: Müşteri, Vergi No and Telefon become hidden. 3. Untick it.
Look for: The three column actions are still there ("26 değer gizli").
Fix: Remove automatically added columns on untick, or say "3 sütun seçili kaldı".
Source: F C51

### M77 · [Minor] · Daily user
Claim: Hiding a column in a 20,001-row file leaves the page without any progress message for about ten seconds.
Repro: http://localhost:8103/ (browser locale tr-TR) · 1280x900 · 1. "Dosya aç" <calisma>/sirdas/F/buyuk.xlsx. 2. Click A and watch.
Look for: For 5–10 s the header stays at "0 değer gizli" and the status still says "yüklendi"; nothing shows that work is going on.
Fix: Show "Hesaplanıyor…" at once and disable copy and export until done.
Source: F C52

### M78 · [Minor] · Daily user
Claim: The floating feedback button covers action buttons.
Repro: http://localhost:8103/ (browser locale tr-TR) · 1280x900 · 1. "Tablo yapıştır", paste, "Tablo yap": `Operasyon|Tutar / Mavi Köprü|850 / Demir Yol|45`, click A and B. 2. Scroll to the key ledger and to the column list. 3. Repeat at 390 px width.
Look for: "Geri bildirim ver" lies over "Yeni oturum başlat"/"Kaldır"; at 390 px it covers the table.
Fix: Add right/bottom space or hide it over controls.
Source: P C51

### M79 · [Minor] · Daily user
Claim: An old file status stays under step 3 after a new text answer is pasted.
Repro: http://localhost:8103/ (browser locale tr-TR) · 1280x900 · 1. "Dosya aç" <calisma>/sirdas/P/in/gidis.xlsx, click A, B, C. 2. "Yanıt dosyasını aç" <calisma>/sirdas/P/in/ai_yanit.xlsx. 3. Paste the text answer "[OPERASYON_1] tamam".
Look for: Below the new counts the line "… hücre geri açıldı. İndirme başlatıldı." remains.
Fix: Clear the file status when the text changes.
Source: F C54

### M80 · [Minor] · Daily user
Claim: Masking own data has no before/after view; the comparison exists only in the sample guide.
Repro: http://localhost:8103/ (browser locale tr-TR) · 1280x900 · 1. "Dosya aç" <calisma>/sirdas/F/maliyet.xlsx, click A. 2. Look for Karşılaştır.
Look for: The guide box with "Önce ve sonrayı karşılaştır" is gone and no other comparison control is on the page.
Fix: Offer the same before/after table in step 2 for the user's data.
Source: F C53

### M81 · [Minor] · Daily user / Turkish language
Claim: Category names in the ledger and filter chips are lower-cased with the Turkish rule and come out misspelt.
Repro: http://localhost:8103/ (browser locale tr-TR) · 1280x900 · 1. "Tablo yapıştır", paste, "Tablo yap": `Müşteri / Ali`, click A; read the ledger and the chips in step 3. 2. Same with `Client / Ali`. 3. "Dosya aç" <calisma>/sirdas/F/calc/satis.xlsx, click A, B, C.
Look for: "musterı", "clıent" (dotless ı), "kısı", "baslık"; for satis.xlsx "musterı kodu", "vergı no" instead of "müşteri kodu", "vergi no".
Fix: Show the original column header instead of the lower-cased label.
Source: P C52, F C41

### M82 · [Minor] · Daily user / first-time visitor (English)
Claim: The English page produces Turkish label names.
Repro: http://localhost:8103/en/ (browser locale en-US) · 1280x900 · Tab "Text", type "Dr. Maria García, john@acme.com, card 4111 1111 1111 1111". Then "Email john@x.com".
Look for: [AD_1], [EPOSTA_1], [KART_1]; "Email [EPOSTA_1]" on the English page.
Fix: Use NAME, EMAIL, CARD in English; check the other type labels (TEL, ADRES, FIRMA, PLAKA).
Source: P C47, F C55

### M83 · [Minor] · Daily user / first-time visitor (English)
Claim: Counts are not pluralised correctly on the English page.
Repro: http://localhost:8103/en/ (browser locale en-US) · 1280x900 · Fresh sample page; read step 2 and the ledger.
Look for: "1 sheets · 6 rows", "Number factor used in 1 columns", "Date shift used in 1 columns", "1 notes", "1 numbers converted", "1 values tagged".
Fix: Singular form for 1.
Source: P C54, F C58

### M84 · [Minor] · Designer
Claim: In the summary the lists of the second and third group float in the middle instead of starting under their headings.
Repro: http://localhost:8103/ (browser locale tr-TR) · 1366x850 · At 1366x850, fresh page. Scroll to "GÖNDERİLECEK DOSYANIN ÖZETİ".
Look for: "Aynı bırakılanlar" heading and its first bullet are about 90 px apart, while "Değiştirilenler" has 20 px.
Fix: Align the group content to the top (align-content: start).
Source: F C37

### M85 · [Minor] · Designer / manager
Claim: Range labels for negative numbers are hard to read.
Repro: http://localhost:8103/ (browser locale tr-TR) · 1280x900 · "Dosya aç" <calisma>/sirdas/F/t8.csv, click F, choose Aralığa çevir.
Look for: Cell shows "-1,6 bin–-1,4 bin".
Fix: Write "−1,6 bin ile −1,4 bin arası".
Source: F C48

## Hypotheses (not for verification)
- Does a workbook with a pivot table lose it, and is its cache cleaned? The crafted file (<calisma>/sirdas/P/in/zengin.xlsx) failed to export, so this could not be seen.
- Would PowerPoint ask to repair the chart when a label is written into its numeric data? Only the XML was checked.
- Do users expect short names ("Selin Hanım", "İnci Gıda AŞ", "Isil Kaya") to count as the hidden value? In tables they stay open.
- Should export be blocked, not only flagged, while "Gizlediğin değerlerden … açık görünüyor" is shown? Today the download runs.
- The random factor seems to lie roughly between 0.5 and 2.6 with four decimals; leading digits and ratios may let someone guess real amounts. The exact range was not seen.
- Whole-week date shifts keep weekday and season; with public holidays or known invoice dates the shift could be inferred.
- The statement about the KVKK announcement of 5 March 2026 could not be checked offline; there is no link to the source.
- A linked relation may leak when one date column is tagged and another one is shifted: equal dates can be matched across columns.
- Labels such as [AD_1_SON] reveal that a surname belongs to person 1; possibly intended.
- "Maskeleme" on ledger rows means "do not mask" but can also be read as the noun "masking"; "Maskelemeyi bırak" may be clearer.
- The number factor is shown in plain sight in the ledger; a screenshot of the page would give away the key.
- The copied sheet carries no instruction for the AI ("keep the labels unchanged"); a ready prompt line might prevent changed labels.
- The floating "Geri bildirim ver" button covers table content at the right edge and uses a different font and corner style.
- Amounts inside Word, PowerPoint and PDF cannot be scaled, only tagged; chart figures (412000 in <calisma>/sirdas/F/zumrut.pptx) go out without a remark.
- The vowel-harmony hint lists suffixes to fix by hand; correcting them automatically may be possible.
- Row numbers skip empty rows in <calisma>/sirdas/F/tipler.xlsx (Excel row 5 is shown as 4), which may confuse when comparing with Excel.
