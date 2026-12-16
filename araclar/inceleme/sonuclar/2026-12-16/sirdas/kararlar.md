| ID | Verdict | Severity | Corrected claim (if Partly) / what you saw | Evidence |
|---|---|---|---|---|
| M1 | Reproduced | 3 |  | V1: a.txt m1: C2 "412345", D2 "412.345 TL", D3 "268500" open, also with ranges; 2nd table "45.250 TL", "3000 TL"; green banner |
| M2 | Reproduced | 3 |  | V2: a.txt m2: Sayfa 1 B2=31494, Sayfa 2 B2=45250, B3=50250, both [OPERASYON_1]; "Özet › Maliyet" only under Aynı bırakılanlar; green banner |
| M3 | Reproduced | 3 |  | V3: a.txt m3, b.txt m3b: "BLUE BRIDGE late", "SIEMENS pump", "Migros" open on EN and TR; "No hidden value is left visible." |
| M4 | Partly | 3 | Names with a directly attached suffix stay open and the green banner shows, but step 2 does carry one generic amber line: "Not: serbest metinde açık giden kişisel veri var (Ad soyad 1)". It does not say that a hidden name is still visible. | V4: a.txt m4 |
| M5 | Reproduced | 3 |  | V5: a.txt m5: "Temizlenenler: 1 görsel."; xl/media/image1.png md5 d51273152a27aa1c9877dc592eaa89a7 = original |
| M6 | Reproduced | 3 |  | V6: a.txt m6: exported C4=82469 (412345×0.2), B2=238046.77; green banner; "C sütunu" under Aynı bırakılanlar |
| M7 | Reproduced | 3 |  | V7: a.txt m7: C2 "02.03.2026 başlangıç" next to B3 "01.02.2027"; green banner |
| M8 | Reproduced | 3 | Date part exact. The side remark "numbers are" holds only for longer numbers: 412345 is tagged in the note, 5200 is not (see below). | V8: a.txt m8: B2 [TARIH_1], C2 "Teslim 02.03.2026"; green banner; b.txt m8b |
| M9 | Reproduced | 3 | The document banner only says that a selected phrase is hidden everywhere (note, footnote, chart); it does not show the text there. | V9: a.txt m9, i.txt: header "gizli 987654", footer "Baltacı özel", comment "ALFA-7", izleme header and comment, pptx note "77777", chart labels: absent from page, present in download |
| M10 | Reproduced | 3 |  | V10: a.txt m10: "ZümrütKonak satır", slide1.xml Zümrüt/a:br/Konak; "ZümrütProjesi devam." with green banner; docx tab and line break also open |
| M11 | Reproduced | 3 |  | V11: a.txt m11: "Müşteri: [AD_1]Zümrüt Projesi"; w:ins keeps "Zümrüt Projesi"; green banner |
| M12 | Reproduced | 3 |  | V12: b.txt m12: (a) 14.03.2026 → 19.12.2026, 1.250.000 → 568.156, 2.400 → 1.091; (b) "[SORUMLU_2] imzaladı."; (c) GİZLENEN 6 with nothing ticked; (d) 12 labels, sample and own merged |
| M13 | Reproduced | 3 |  | V13: b.txt m13: Özet B2 45250 → 17766, B3 50250 → 19729 (factor 2,547); "12 hücre geri açıldı. İndirme başlatıldı." |
| M14 | Partly | 3 | Only an unmasked field with the same name as a masked one is divided: "Mavi Köprü".tutar 1 → 0.4 (factor 2,5). In the restored file musteri.maas stays 45000.5 and para stays "1.250.000,50 TL"; those change (18000.2, "500.000,2 TL") only when the JSON is pasted as text into step 3. As written the factor also cannot be set (locked by the sample); "Seçimi temizle" first makes it possible. | V14: c.txt m14, d.txt m14, e.txt m14 and g.py output: 7 fresh runs |
| M15 | Reproduced | 3 |  | V15: b.txt m15: note returns "425 TL harcadı, 04.08.2025 başlangıç" |
| M16 | Reproduced | 3 |  | V16: b.txt m16: "Mavi Köprü toplam 1.700.000 TL", "3 yer geri açıldı"; xlsx Özet 1702090, 2025-06-16 unshifted, "12 hücre geri açıldı"; cevap.docx "26.813 TL" |
| M17 | Partly | 3 | Only numbers written without a thousands separator stay (2000, 2050, 1900, 2099, "2000,00 TL", "₺2000"); "2.000 TL" and "1.950 TL" are converted correctly. The sent table itself uses the form without separator. | V17: b.txt and c.txt m17 |
| M18 | Reproduced | 3 |  | V18: b.txt m18: "Demir Yol 90" and 850; "1 sayı geri çevrildi"; "90,00 TL" stays too |
| M19 | Reproduced | 3 |  | V19: b.txt m19: 4,2 milyon, 4.2M, 26,813, 26.8K, 26.8 bin, 1,2 milyon unchanged; only 26813 → 13406.5 |
| M20 | Reproduced | 3 | Seen for the bin-style label; "1,2 milyon–1,4 milyon" came back unchanged. | V20: b.txt m20: "0–200 bin" → "0–100 bin" |
| M21 | Reproduced | 3 |  | V21: b.txt m21: only "16 June 2025" changed |
| M22 | Reproduced | 3 |  | V22: b.txt m22: 1.25→2.25, 0.34375→1.34375, 2.5→3.5, column E not selected; PDF 54:00, 32:15, 84:00; preset for E "Tarihi kaydır" |
| M23 | Reproduced | 3 |  | V23: b.txt m23: 1003 and 1004 both 720; restored 1001,1002,1003,1003 |
| M24 | Partly | 3 | Word: target keeps "Zumrut%20Konak" and the message lists "bağlantı adresleri" as cleaned. PowerPoint: target keeps "Zumrut-Konak" too, but its message does not claim that links were cleaned. | V24: b.txt m24 |
| M25 | Reproduced | 3 |  | V25: c.txt m25: comment, PI and "Mavi <i>Köprü</i>" unchanged; second file comment unchanged; green banner |
| M26 | Reproduced | 3 |  | V26: b.txt m26: header and A2 = [ZUMRUT_KONAK_1]; same in sharedStrings.xml |
| M27 | Reproduced | 3 |  | V27: b.txt m27: "ağaoğlu tekstil arandı", "yıldırım inşaat tahsilat bekliyor"; green banner |
| M28 | Reproduced | 3 |  | V28: b.txt m28: "Er geldi", "Ay hesabı kapandı" open, Koç replaced; green banner |
| M29 | Reproduced | 2 |  | V29: b.txt m29: hidden="1" on row 3 and column B, values exported; satis.xlsx names only "Maliyet Gizli"; G has no mark, costs exported |
| M30 | Reproduced | 3 |  | V30: b.txt m30: lower-case repeats open, list empty, green banner |
| M31 | Reproduced | 3 | In (a) "Sarah Cole" was masked as [OWNER_1] through the sample key, so only "Dear John Smith" is listed. | V31: b.txt m31: +1 415 … open and unlisted in EN and TR |
| M32 | Reproduced | 2 |  | V32: b.txt m32: all three open, no amber list, Tarih off |
| M33 | Reproduced | 3 |  | V33: b.txt m33: "45 bin TL", "USD 1,200.00", "14/03/26" open and not listed; 1.250.000,50 TL tagged |
| M34 | Reproduced | 2 |  | V34: b.txt m34: output and list identical after the click, no message |
| M35 | Reproduced | 3 |  | V35: b.txt m35: "Adres: [ADRES_1] oldu."; "Adres: [ADRES_1]: [PLAKA_1]", ledger value ends in "Plaka" |
| M36 | Reproduced | 3 |  | V36: c.txt m36: w:alias, w:tag, bookmark "Zümrüt_Projesi"/"Zumrut_Konak", p:cSld name="Zümrüt Konak" |
| M37 | Reproduced | 3 |  | V37: c.txt m37: "Ali Sezer borcunu ödedi, teşekkürler."; only [AD_1] = Ali Sezer |
| M38 | Not reproduced | – | After "Bu sayfayı kopyala" (or Excel export) the labels and factor stay: [OPERASYON_1] still opens as Başka Saha; message "4 anahtar eklendi. Bu oturumda zaten anahtar vardı: sayı katsayısı ve tarih kaydırması bu oturumunki kaldı." | V38: c.txt m38, d.txt m38 (3 runs) |
| M39 | Reproduced | 3 |  | V39: c.txt m39: no dialog after real clicks; sample back, key gone |
| M40 | Reproduced | 3 |  | V40: c.txt m40: no dialog, URL /?lang=tr, sample and its labels |
| M41 | Reproduced | 3 |  | V41: c.txt m41: "Tel 266 61.5 45 67", "TR33 0006 502.5", "satır 600", "5.000 adet" |
| M42 | Reproduced | 3 |  | V42: c.txt m42: "1 350 000 TL" |
| M43 | Reproduced | 3 |  | V43: c.txt m43: unchanged, no button in the HTML, "0 etiket çevrildi" |
| M44 | Reproduced | 3 |  | V44: c.txt m44: "16–13 Ekim 2025" |
| M45 | Reproduced | 2 |  | V45: c.txt m45: as described, only [MUSTERI_99] warned |
| M46 | Reproduced | 3 |  | V46: b.txt m16, d.txt m46: formulas unchanged; LibreOffice shows 0 and #N/A |
| M47 | Reproduced | 3 |  | V47: c.txt m47: sheets Maliyet/Özet, formula 'Sayfa 1'!B2:B4; LibreOffice #NAME? |
| M48 | Reproduced | 2 |  | V48: c.txt m48: sample answer kept, badge hidden, "Demir Yol … 455.900 TL", invented-label warning |
| M49 | Reproduced | 2 |  | V49: c.txt m49: "Mavi Köprü" open after reselecting, A pressed, Etiketle, green banner |
| M50 | Reproduced | 2 |  | V50: c.txt m50: three files give no download and the internet message; work after unticking; m_table_rel.xlsx exports |
| M51 | Reproduced | 3 |  | V51: c.txt m51: no xl/charts or xl/drawings in the three outputs; "İndirme başlatıldı. Biçim korundu." |
| M52 | Reproduced | 3 | Label was [OZEL_1]. | V52: c.txt m52: numCache <c:v>[OZEL_1]</c:v>; embedded workbook empty |
| M53 | Reproduced | 3 |  | V53: c.txt m53: …567890 → …567000 on screen, in download and restored file |
| M54 | Reproduced | 3 |  | V54: c.txt m54: "�i�li; I��k"; "M��teri"; normal loaded status; UTF-8 file fine |
| M55 | Reproduced | 2 |  | V55: c.txt m55: B2:B4 data type string; same from a CSV |
| M56 | Reproduced | 2 |  | V56: c.txt m56: preset Katsayıyla ölçekle; C2 = 0.35476 (factor 1,9176), format 0.0% |
| M57 | Reproduced | 2 |  | V57: c.txt m57: [START_1]/[START_2]; 05/04/2026 → 27/04/2025; [DATE_1]/[DATE_2] with Tag |
| M58 | Reproduced | 2 |  | V58: d.txt m58 (scrollWidth 288 in 229 px), shots/m58a.png, shots/m58b.png |
| M59 | Reproduced | 1 |  | V59: d.txt m59: bar 301 px, hidden tab 1004×300, resize vertical; shots/m59.png |
| M60 | Partly | 2 | Focus does drop to BODY after every toggle and action change, but the next Tab does not start at the top of the page: it lands on column letter A (after a toggle) or on the first action list (after an action change). | V60: d.txt and e.txt m60 |
| M61 | Reproduced | 2 |  | V61: d.txt m61: 55 grid stops, 79 presses, all cells tabindex 0 |
| M62 | Reproduced | 1 |  | V62: d.txt m62: focus stays on tabTable, all four tabindex 0 |
| M63 | Reproduced | 3 |  | V63: d.txt m63: 6000 → 6001; "1,5 milyon" → "0,7 milyon" and stays |
| M64 | Reproduced | 3 |  | V64: d.txt m64: 2025-12-29 sent, 2026-03-02 back, no time |
| M65 | Reproduced | 2 |  | V65: d.txt m65: [VADE_1], [TARIH_1] |
| M66 | Reproduced | 3 |  | V66: d.txt m66: 14.03.2026 on screen and clipboard; export 2026-03-14 09:30 |
| M67 | Reproduced | 2 |  | V67: d.txt m67: 1250.75, 12507.5, 0.1; clipboard 1516.1592, 15161.591 |
| M68 | Reproduced | 2 | The default export of this file fails first with the internet message (see M50); cells checked after unticking "Biçimi koru". | V68: d.txt, e.txt m68: H2:H8 empty, normal loaded status |
| M69 | Reproduced | 2 |  | V69: d.txt m69: -765,13; [KAR_1] for (2.300,00); 6,4%; [KAR_2] for %8 (numbering differs) |
| M70 | Reproduced | 2 |  | V70: d.txt m70 |
| M71 | Reproduced | 2 |  | V71: d.txt m71: "Ad: gönderilmiyor" with "Açık giden başlıklar: Ad, Bölge"; t8.csv same with Tutar |
| M72 | Reproduced | 2 |  | V72: d.txt m72: row 8 and Özet header both [MUSTERI_KODU_6] |
| M73 | Reproduced | 2 |  | V73: d.txt m73: [TEL_1], [TEL_2], [TEL_3] |
| M74 | Reproduced | 1 |  | V74: d.txt m74: "Mavi Köprü'e", "Mavi Köprüun", no suffix list shown |
| M75 | Reproduced | 2 |  | V75: d.txt m75 |
| M76 | Reproduced | 2 |  | V76: d.txt m76: columns B, C, D still selected, "26 değer gizli" |
| M77 | Reproduced | 2 |  | V77: e.txt m77: 9 s twice, header "0 değer gizli", status "yüklendi", copy enabled |
| M78 | Partly | 1 | At 1280 px it covers "Yeni oturum başlat", the ledger "Maskeleme" buttons, "Kaldır" and "Kopyala". At 390 px it shrinks to a round icon that covers part of "Kaldır"; this table itself is not covered. | V78: e.txt m78; shots/m78_1280_resetAll.png, shots/m78_390_colPanelbuttonnth0.png |
| M79 | Reproduced | 1 |  | V79: d.txt m79: "1 etiket çevrildi" with "12 hücre geri açıldı. İndirme başlatıldı." |
| M80 | Reproduced | 1 |  | V80: d.txt m80: guide hidden, no comparison text or control |
| M81 | Reproduced | 1 |  | V81: d.txt, e.txt m81: "musterı", "clıent", "kısı", "baslık", "vergı no" |
| M82 | Reproduced | 1 |  | V82: d.txt m82: [AD_1], [EPOSTA_1], [KART_1] |
| M83 | Reproduced | 1 | Not every quoted string was seen ("1 notes" was not). | V83: d.txt m83, i.txt: "1 sheets", "1 columns", "1 labels", "1 dates", "1 numbers converted" |
| M84 | Reproduced | 1 |  | V84: shots/m84.png: heading top to first bullet row 86 px against 30 px |
| M85 | Reproduced | 1 |  | V85: d.txt m69: "-1,6 bin–-1,4 bin" |

Evidence files are in this folder (a.txt to i.txt are script outputs, made by a.py to i.py). Every check started from a fresh browser context; factor and shift differ per load.

## Seen while verifying (not counted)
- Reproduced from a fresh start: loading a saved key renumbers labels and changes the factor when the table was copied with Ctrl+C or not yet copied/exported; status only "4 anahtar yüklendi." (e.txt m38, d.txt m38 "none"). This is the part of M38 that is real.
- Reproduced from a fresh start: in a tagged number column, a four-digit value repeated in another cell (5200) stays open with the green banner; 412345 is spread (a.txt m8, b.txt m8b).
- Reproduced from a fresh start: with only the sample on the page, opening a file in "Alanlar" locks the number factor ("Bu oturumda sayılar zaten bu katsayıyla maskelendi…"); "Yeni oturum başlat" does not help, because the sample is loaded again (e.txt m14, m12c).
- Seen in M63: with only the amount column scaled, the untouched codes 1001 to 1004 come back as 1395 to 1399 (same cause as M15/M41).

85 candidates · 78 reproduced · 6 partly · 1 not reproduced · 0 not testable
