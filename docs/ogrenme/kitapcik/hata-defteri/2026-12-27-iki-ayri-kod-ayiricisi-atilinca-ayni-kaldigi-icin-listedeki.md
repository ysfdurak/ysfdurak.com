<!-- bolum: Ürün ve iş mantığı -->
### İki ayrı kod, ayırıcısı atılınca aynı kaldığı için listedeki tek koda bağlandı
**Etiket:** proje=otopano · tarih=2026-12-27 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** otopano, `html/src/fx.js` (diagnose), `excel/src/Otoformul.vba` (KeyClash)
**Ne oldu:** Tabloda `AB12-345` ve `AB1-2345`, listede `AB12345` varken ikisi de kendiliğinden aynı kayda bağlanıyordu. Çakışan kodlu 20 sette 74 yanlış kesin eşleşme; sonra 0.
**Kök neden:** Çakışma yalnız düzeltilecek değerler arasında ve yalnız tek tür ayırıcılı kodda aranıyordu; listede aynen bulunan ya da başka biçimdeki değer sayılmıyordu.
**Nasıl yakalandı:** Üçüncü güçlendirme (27 Aralık 2026): bilerek çakışan kod üretilen kendi kümesiyle.
**Düzeltme:** otopano #35: aynı harf ve rakamların bölünüşü tablonun bütün farklı değerlerinde karşılaştırılıyor, çelişki varsa hepsi soruluyor.
**Kural:** "Kesin" eşleştirme kararı yalnız iki değere değil, iki sütunun bütün değerlerine bakılarak verilir.
**Koruma:** otopano `html/test/eslesme.js` ve `excel/test/ar/eslesme.py` (ortak durumlar "uzun kod çakışması"; CI) ortak: yok: kural bu ürünün eşleşme ve okuma koduna özgü.
**Türdeş:** Baştaki sıfır ve telefon kuralında çakışma listede aranıyor, tabloda aranmıyor; dokunulmadı.
**Anahtar:** çakışma, ayırıcı, noktalama, kesin, bire bir
