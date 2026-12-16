# Sırdaş fixed build: independent check (V2)

Checked at http://localhost:8103/ and /en/, fresh browser context per check. Scripts a.py to n11.py and their .txt outputs are in this folder.

## 1. Old severity-3 items

Result: none is fully there; 1 partly (M16); the other 48 are gone as reported.

| ID | Result | What I saw |
|---|---|---|
| M1 | gone | All repeats tagged or hidden, with scale and with ranges (C2 [TUTAR_1], D2 "[TUTAR_1] TL", D3 "bedel [TUTAR_2]"); second table the same |
| M2 | gone | Özet B2/B3 exported as [MALIYET_1]/[MALIYET_2]; step 2 also asks about "Özet › Operasyon" |
| M3 | gone | BLUE BRIDGE, SIEMENS, Migros tagged on TR and EN |
| M4 | gone | Suffixed names become [OPERASYON_1]de, …nün, …un |
| M5 | gone | No xl/media in the download |
| M6 | gone | 82469 listed as "sonuç gerçek haliyle gidiyor" with a hide button; no green banner (value still exported if ignored) |
| M7 | gone | C2 = "[TARIH_1] başlangıç" |
| M8 | gone | C2 = "Teslim [TARIH_1]"; 5200 is also spread now |
| M9 | gone | Header, footer, comments, notes, chart labels are shown as own sections in the source text |
| M10 | gone | Line break and tab variants masked in pptx and both docx |
| M11 | gone | w:ins now holds [OZEL_1] |
| M12 | gone | Own text/file/key starts clean: date and amounts unchanged, 0 hidden with nothing ticked, 4 own labels only |
| M13 | gone | Özet returns 45250 and 50250 |
| M14 | gone | All unmasked fields identical after restore (8 fresh runs, file and pasted) |
| M15 | gone | Note comes back unchanged |
| M16 | **partly** | The old repro is right now (850.000 TL, 851045, shifted date, 48.250 TL). But in a new column or table whose header is not a money word (KDV), amounts stay masked next to real ones and nothing says so: see N3 |
| M17 | gone | 2000 → 1000, 2050 → 1025, 2000,00 and ₺2000 converted |
| M18 | gone | 45 and 850 both back; 90,00 TL → 45 TL |
| M19 | gone | milyon, M, K, bin and 26,813 all converted; unsure ones listed |
| M20 | gone | "0–200 bin" unchanged |
| M21 | gone | All four US/ISO forms shifted and listed as unsure |
| M22 | gone | Serials 1.25 / 0.34375 / 2.5 unchanged; preview 30:00; preset for E is Etiketle |
| M23 | gone | Preset Etiketle; 1001–1004 restored correctly |
| M24 | gone | Targets are https://baglanti.invalid/… in docx and pptx |
| M25 | gone | Comment, PI and split value masked; the namespace URI that keeps the name is reported as open |
| M26 | gone | Label is [SUTUN_A_1] |
| M27 | gone | "[MUSTERI_2] arandı", "[MUSTERI_1] tahsilat bekliyor" |
| M28 | gone | "Er", "Ay" stay but are listed with a hide button, no green banner |
| M30 | gone | Both repeats [AD_1] |
| M31 | gone | +1 415 … → [TEL_1] on EN and TR |
| M33 | gone | All three tagged; leftovers listed |
| M35 | gone | Amount, line break and "Plaka" kept |
| M36 | gone | alias/tag/bookmark/slide name cleaned |
| M37 | gone | Second text gets [AD_2]; answer opens as Mehmet Kara |
| M39 | gone | beforeunload prompt appears after copy |
| M40 | gone | Table and labels survive the language switch |
| M41 | gone | Phone, IBAN, satır 1200, 10.000 adet unchanged |
| M42 | gone | 850 000 TL |
| M43 | gone | 850.000TL ve TL850.000 |
| M44 | gone | Both days move (4–18 Kasım 2024), listed as unsure |
| M46 | gone | Formulas rewritten with "Mavi Köprü", 850000; LibreOffice calculates 850000 and 1000 |
| M47 | gone | =SUM(Maliyet!B2:B4) → 50250 |
| M51 | gone | Still removed, but announced before export and in the message ("1 grafik", "1 metin kutusu ya da şekil") |
| M52 | gone | Chart point dropped and reported; no label in numCache |
| M53 | gone | 12345678901234567890 kept on screen, in download and after restore |
| M54 | gone | cp1254 read correctly and stated in the status |
| M63 | gone | 6000 back as 6000; 1,5 milyon and 999999999999,99 exact |
| M64 | gone | Time kept both ways |
| M66 | gone | 14.03.2026 09:30 on screen and in clipboard |

Seen on the side, old lower-severity items still there: M59 (tab bar 301 px), M74 ("Mavi Köprüun" not listed), M81 ("musterı", "vergı no"), M82 ([AD_1], [EPOSTA_1] on /en/), M83 ("1 sheets", "1 columns"). Not a full recheck of severity 2 and 1.

## 2. New problems

Base table for restore tests (TAB separated): `Operasyon|Tutar|Adet / Mavi Köprü|120000|14 / Demir Yol|80000|250 / Kuzey|12500|9`, click A and B, factor 2,4731 (sent: 296772, 197848, 30914).

### Severity 3 (wrong, lost, leaked)
- **N1 CSV answer with commas: names are opened, amounts and dates stay masked, no warning.** Paste `Operasyon,Tutar,Adet⏎[OPERASYON_1],296772,14⏎[OPERASYON_2],197848,250` → "Mavi Köprü,296772,14", status only "2 etiket çevrildi". Same on /en/ and when the answer is opened as a .csv file. Dates in such rows stay shifted too. Semicolon, TAB and Markdown tables are right. (n7.txt csvr, n9.txt csvfile, n10.txt en2)
- **N2 A number on the line after "TL"/"USD" is treated as money, so numbered lists and years change.** Paste `1. [OPERASYON_1]: 296772 TL⏎2. [OPERASYON_2]: 197848 TL⏎3. [OPERASYON_3]: 30914 TL⏎4. Diğer` → list numbers 1, 1, 1,2, 1,6. `Toplam 296.772 TL⏎2026 yılında` → "819,2 yılında"; `…TL⏎2 ay sonra` → "1 ay sonra"; also on one line: `3000 TL 2 müşteri` (factor 2) → "1 müşteri". Listed under "emin olamadım", but converted by default. Happens with any factor, TR and EN. (n9.txt lst, n10.txt jsv)
- **N3 (= rest of M16) Derived amounts in an answer file stay masked without a word.** Export the base table, add column D "KDV" = Tutar × 0,20 and open it as the answer: Tutar 120000 (real) beside KDV 59354.4 (real is 24000); status "9 hücre geri açıldı. İndirme başlatıldı." Same for a Word table with a KDV column and for a new JSON field "KDV". A column named "Tahmini 2027 bütçesi (TL)" is converted. In a larger sheet the KDV total row was converted while most rows above it were not. (n8.txt derived, n7.txt xlr, n9.txt csvfile)
- **N4 Shares with three decimals after a money field in pasted JSON are multiplied up and the JSON breaks.** Paste `{"tutar":296772,"pay":0.565}` → `{"tutar":120000,"pay":228,5}`; 0.376 → 152. Listed as unsure, converted by default. Opening the same JSON as a file keeps 0.565. (n10.txt jsv)
- **N5 A hidden name that touches a letter or digit stays open with the green banner.** Metin tab: `Zümrüt Konak hazır. 2026Zümrüt Konak raporu.`, mask "Zümrüt Konak" → "2026Zümrüt Konak raporu" stays. Word: "Proje", a Wingdings arrow (w:sym), then "Zümrüt Konak" in the next run: the arrow is not read, so the name looks glued and stays in word/document.xml. Table: "Mavi Köprü2" stays. (n5.txt glue1–3, sym; n11.txt)
- **N6 A hidden full name in reversed order stays open with the green banner.** `Personel|Not / Mehmet Öztürk|Öztürk, Mehmet / Sabit|z`, click A → B2 unchanged. Same for "Köprü, Mavi", "Mavi/Köprü", "Zümrüt “Konak” projesi", "Mehmet Can Öztürk" and the address mehmet.ozturk@x.com. (n2.txt iso, n5.txt rev, cite)
- **N7 A hidden date as 20260302 or "2026 Mart 2" stays open with the green banner.** `Tarih|Not / 02.03.2026|20260302 / 03.04.2027|z`, click A. Next to a shifted date this gives the shift. (n1.txt dates, n2.txt)
- **N8 Excel number format keeps the hidden name.** in/numfmt.xlsx: A2 "Zümrüt Konak", C2 = 12 with format `0" Zümrüt Konak"`. Click A, B → the grid shows "12 Zümrüt Konak", the green banner shows, the name is in xl/styles.xml and visible in the cell. Biçimi koru off is the same. (n4.txt fmt)
- **N9 Percent-encoded names in links stay open with the green banner.** JSON or text with `https://x.com/?m=Mavi%20K%C3%B6pr%C3%BC`, value "Mavi Köprü" hidden. (n11.txt jsf, metin)

### Severity 2 (misleading)
- **N10 Rounded hidden amounts stay open with the green banner:** 412345 hidden, note "412 bin TL", "412,3 bin TL", "412K", "0,41 milyon". Exact ones (45 bin, 1,25 milyon) are tagged. (n2.txt)
- **N11 Day and month of a hidden date ("2 Mart", "02.03") stay open with the green banner.** (n2.txt)
- **N12 A hidden product of open columns is not mentioned:** Adet 5 and Birim Fiyat 250 open, Tutar 1.250,00 scaled to 2.064,25, green banner; the factor follows by one division. (n10.txt over F)
- **N13 Phone restored in a broken form:** hidden "0532 123 45 67"; "+90 532 123 45 67" is sent as "+[TELEFON_1]" and returns as "+0532 123 45 67"; "(0532) 1234567" returns as "(0532 123 45 67". (n11.txt tel)
- **N14 JSON types and spellings change on round trip:** untouched `"liste":["412345.5",412345.5]` returns as two numbers from the file, as two strings when pasted; "412.345,50 TL" returns as "412345.5 TL", "2 Mart 2026" as "2026-03-02". (n8.txt js, n11.txt jsf)
- **N15 XML element named like the hidden value is destroyed:** `<k><ad>Mavi Köprü</ad><Mavi_Köprü>1</Mavi_Köprü></k>`, tick k/ad → output has `&lt;[AD_1]&gt;1&lt;/[AD_1]&gt;`; after restore it is still text, not an element. A DOCTYPE entity is masked but not restored. Rare. (n11.txt xmlr, n8.txt js)
- **N16 Quantity cells equal to any hidden amount become amount labels:** `Ad|Tutar|Adet / A|1000|2000 / B|2000|1000`, click B → Adet = [TUTAR_1], [TUTAR_2], so the AI cannot sum quantities; "2026 yılı" is tagged when an amount is 2026. Restores correctly. (n6.txt collide, n7.txt year)
- **N17 In a pasted partial table an unmasked number equal to a masked one is halved:** Tutar 1000 sent as 2000, Adet 2000 open; `| Ad | Tutar | Adet |` row `| A | 2000 | 2000 |` → "1000 | 1000". Listed as unsure. A copy of the whole sheet is right. (n6.txt collide)
- **N18 Money ranges come back half converted:** `247.310–494.620 TL` → "247.310–200.000 TL" (real 100.000–200.000). The first number is listed as left. (n6.txt ai)
- **N19 Hidden sheets of an .ods file are exported and not announced;** the same file as .xls or .xlsx leaves them out and says so. in/full.ods, click A, B, C, export: four sheets (labels applied). (n10.txt ods)
- **N20 False alarm on percent columns:** amount "12.500" hidden and "12,5%" in another column → "12,5 (küçük sayı)" as possible match, also listed for 12,5 → %12,5. F/t8.csv, click B. (n9.txt t8)

### Severity 1
- Word style names, list numbering text and theme names keep the name; the app reports them as open and says so again on download, but there is no way to hide them in the app (n5.txt num, style, theme).

## 3. What held up
Word: split runs, footnote mark inside a name, field codes, text boxes, equations, tracked moves, deletions and insertions, no-break spaces, hyphens, document variables, custom XML, custom properties, people list, quick parts text. PowerPoint: notes, master, layout, SmartArt, modern comments, section and show names, tags, tooltips. Excel: comments, validation lists, conditional formats, filter criteria, header/footer, defined names, properties, hidden sheets, rich text, mailto links. Totals, averages, differences, VAT, Markdown tables, escaped and bare labels, signs, "bin/milyon" and dates were right in text answers. Key saved, loaded in a fresh session, answer exact. Ordinary text without hidden values gave only small name hints (Genel Kurul, Microsoft Excel); a 12-row order table gave "Aydın" (reasonable) and no alarm for Tutar or date columns.
