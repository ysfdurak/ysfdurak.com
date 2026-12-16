# V3: short re-check of N1-N20 (Sırdaş, 8103) and secret leaks (Measure Sieve, 8102)
Fresh browser context per check, TR (tr-TR) unless noted. V2 scripts rerun (n*.txt) plus varied values (v1-v5.py: v_*.txt, w_*.txt, y_*.txt). Measure: m/r1, r2, r3, r6.py.

## N1-N20
| ID | Result | Seen |
|---|---|---|
| N1 | **partly, sev 3** | Plain comma CSV is right now. A row stays masked (amount and date, label opened, no warning) if any cell has text with a number ("ilk 3 ay", "01.12.2025 sonrası"), a label followed by text ("[AD_1] ile"), or a semicolon. Other rows of the same answer are converted. Same when opened as .csv. |
| N2 | gone | Lists, years, "2 ay", "TL 2 müşteri" kept. "TL 2 ve 5 gün" → "TL 1", listed as unsure. |
| N3 | **partly, sev 3** | KDV, Komisyon, Hedef, "KDV (%20)" etc. converted in xlsx, docx, csv, json. Still masked without a word: headers "KDV %20", "%20 KDV", "Yüzde 20 KDV", "Artış %10", "%10 artışla", "İndirim %5 sonrası", "Pay Tutarı", "Pay (TL)", "Payı", "Adet Başına", "Kişi Başı", "Oran Farkı"; EN "Share (USD)", "+10%". In xlsx and in pasted tables. |
| N4 | gone | 0.565, 0.125, 1.333 kept |
| N5 | gone | 2026…, …2, w:sym, glued runs masked. Only "xSelin Arıkanx" (letters on both sides) stays with the green banner. |
| N6 | partly, sev 2 | Two-word names: all orders masked or listed. Three words, "Derya Çınar Öz" hidden: "Çınar Öz Derya", "Derya Öz", "Derya Ç. Öz" stay with the green banner. |
| N7 | partly, sev 2 | 20251117 and "2025 Kasım 17" masked (also in file names). 17112025 and 251117 stay with the green banner. |
| N8 | gone | Number format masked and restored |
| N9 | gone | %20, +, %2C forms masked and restored exactly |
| N10 | gone | Listed as "yuvarlanmış tutar olabilir" |
| N11 | gone | Listed |
| N12 | gone | "Adet × Birim Fiyat" warning with a hide button |
| N13 | partly, sev 1 | Whole numbers now, but all forms return as "0544 765 43 21"; "0090 544 …" returns as "0090 0544 765 43 21" |
| N14 | partly, sev 2 | JSON exact now. In Excel and CSV tables: see P3. Reversed names return in normal order. |
| N15 | gone | Element kept and reported as open; entity restored |
| N16 | gone | Quantities stay and are listed |
| N17 | gone | 1000 / 2000 right in Markdown, ; , CSV |
| N18 | gone | Both ends converted |
| N19 | gone | Hidden sheets left out and announced |
| N20 | gone | No alarm |

## Round trips (masked output put back unchanged)
| Type | Equal? | Note |
|---|---|---|
| xlsx | **no** | All names, amounts, dates right; two note cells changed: "1,25 milyon TL" → "1.250.000,00 TL TL", "17 Kasım 2025 sonrası" → "17.11.2025 sonrası" (P3). Formulas in the masked file are already values. |
| csv | yes | As copied text (TAB). The same content written as comma CSV is not equal: 3 of 5 data rows differ, with masked amounts or dates left in them (N1) and one amount note cut at its comma ("96.400,50 TL" opened without quotes). |
| docx | yes | text and table |
| json | yes | byte-equal, file and pasted; only after true and null were taken out of my file (P1) |
| pasted table | yes | |

## AI-like answers with totals
1. Text: numbered list, total, average, part sum, dates: all right (284.350; 71.087,5; 136.650).
2. Markdown table with "KDV %20": amounts and "KDV dahil" right, whole "KDV %20" column and its total still masked, no warning (N3): 96.400 beside 26.400 (real 19.280).
3. CSV with unit cost and running total: right except one running total (212858, real 155450) left as is, but listed as unsure.

## New problems
- **P1, severity 3: JSON that contains true, false or null cannot be masked.** Alanlar tab, Dosya aç, file `{"ad":"Selin Arıkan","aktif":true}` (or `"not":null`), tick "ad": step 2 keeps saying "Henüz hiçbir şey gizlenmedi", "Metni kopyala" and "JSON indir" stay disabled, no error. TR and EN. One such value anywhere in the file is enough, nested too. Without it the same file works. XML, Excel TRUE cells, text tab and JSON answers with true/null are fine. Nothing leaks. (w_js1.txt, y_jsb.txt, shots/jsb.png)
- **P2, severity 2: IBAN without "TR" stays open with the green banner.** Hidden TR330006100519786457841326, note has 330006100519786457841326 (also with spaces). (w_ident.txt; was already so in V2's n2.txt, not reported there)
- **P3, severity 2: "TL TL" after restore.** Excel column with format `#,##0.00 "TL"`, 1250000 hidden, note "1,25 milyon TL" → "1.250.000,00 TL TL"; "45 bin TL, 45K" → "45.000,00 TL TL, 45.000,00 TL". With other formats the spelling is kept. "17 Kasım 2025" returns as "17.11.2025". (y_tl.txt, y_rtj2.txt)
- Severity 1: hiding an Excel TRUE column gives back the text "TRUE", not a boolean.

## Measure Sieve
- **N1 (and M10) gone.** R1, R2, R3 files: every key, webhook path and query secret is *** on screen, in .md, .html and Excel copy, EN and TR (TR: R3 only). Own file R6.pbit: 17 parameter names, 8 URLs (Teams, Discord, Telegram, Azure sig, api-key, gizli_anahtar …), headers, Query and Content secrets: none visible. DateKey, KeyColumn and the like still shown (right).
- R3 still shows "Kod", "TenantId", "Env": not clearly secrets.
- **N2 gone.** DAX text, calculated column, RLS filter, descriptions are ***. Only "api key DVAL5" (description, no : or = between) stays: severity 1.
- **N3 not rechecked** (not a leak).
