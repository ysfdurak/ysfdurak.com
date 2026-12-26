<!-- bolum: Ürün ve iş mantığı -->
### Düzeltilen 13 haneli barkod 8,69E+12 görünüyordu
**Etiket:** proje=otopano · tarih=2026-12-26 · ciddiyet=orta · bulan=claude · uygulanir=masaustu
**Nerede:** otopano Excel eklentisi · Veriyi düzelt › Eşleşme kontrolü, "Metin olarak kayıtlı sayı" düzeltmesi (`excel/src/Otoformul.vba` `ReplaceIn`)
**Ne oldu:** Sonunda boşluk olan metin barkodlar sayıya çevrilince hücrede `8,6907E+12` göründü. Değer doğruydu ve satırlar eşleşti, ama kullanıcı barkodu okuyamıyordu; sütunu genişletmek de düzeltmiyordu.
**Kök neden:** Düzeltme hücre biçimini "Genel" yapıyordu. Excel Genel biçimde 11 haneden uzun tam sayıyı bilimsel gösterimle yazar. LibreOffice aynı sayıyı bütün haneleriyle gösterdiği için CI'daki sınama bunu göremedi.
**Nasıl yakalandı:** Gerçek Excel denemesinde (Microsoft 365, Windows 11) barkod sütunu düzeltildikten sonra ekran görüntüsünde.
**Düzeltme:** Taslak (otopano #33, birleşmedi). 11 haneden uzun tam sayı `0` biçimiyle yazılıyor. Düzeltme gerçek Excel'de yeniden denenmedi.
**Kural:** Hücreye sayı yazan düzeltme, o alanda görülen en uzun sayıyla gerçek Excel'de bakılarak denenir; "değer doğru" yetmez, hücrede görünen de okunur. LibreOffice ile Excel'in farklı gösterdiği yerde sınama görüneni değil biçim kodunu denetler.
**Koruma:** otopano `excel/test/ar/eslesme.py` U5 durumu (derleme.yml, her PR'da: 13 haneli iki barkodun biçim kodu `0`). Görünen yazı LibreOffice'te sınanamıyor; gerçek Excel denemesi elle. ortak: yok: yalnız Excel'e hücre yazan eklentide var.
**Türdeş:** Aynı eklentide sayı yazan öteki düzeltmeler (Temizle ve karşılaştır, Ayıkla) uzun sayıyla denenmedi; açık. Bütçe Sapması'nın VBA sürümü uzun kod yazmıyor; bakılmadı.
**Anahtar:** barkod, 13 hane, bilimsel gösterim, E+12, Genel biçim, sayı biçimi, gerçek Excel, LibreOffice farkı, eşleşme kontrolü, Otopano
