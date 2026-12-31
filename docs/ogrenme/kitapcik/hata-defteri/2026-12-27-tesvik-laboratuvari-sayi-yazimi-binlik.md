<!-- bolum: Ürün ve iş mantığı -->
### Dökümde İngilizce binlik yazımı (12,500) on iki buçuk okundu, satır toplamı binde bire düştü
**Etiket:** proje=tesvik-laboratuvari · tarih=2026-12-27 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** tesvik-laboratuvari, web/js/kalibre.js (sayiOku, dokumOku), mcp/server.mjs
**Ne oldu:** "12,500" yazan dökümde satırlar 12500, 13250, 11000 yerine 12,5 / 13,25 / 11 okundu; 20 kişi x 12 ayda toplam 3.099.998 yerine 3.099,998, ortalama hız 91,27 yerine alt sınır 5,00 çıktı. Uyarı yoktu, okunan toplam ekranda görünmüyordu. Aynı sütunda "12.500" ile "12,500" karışınca kişi hızı 97,49 yerine 47,38 oldu.
**Kök neden:** Döküm okuyucu kendi sayı işleviyle hep Türkçe yazımı varsayıyordu; depoda dil duyarlı ve belirsizi bildiren ortak çözücü (ice-aktarma.js sayiCoz) varken kullanılmıyordu. Arayüz dili sayı okumaya hiç ulaşmıyordu.
**Nasıl yakalandı:** Zor veri turu (27 Aralık 2026): İngilizce başlıklı, tırnaklı "12,500" CSV ile; beklenen değerler elle ve betikte üretilen tam sayıların toplamıyla.
**Düzeltme:** tesvik-laboratuvari #40: sütunlar ortak çözücüyle okunuyor; iki anlamlı sütunda araç hangi yazımla okuduğunu söylüyor, iki düğmeyle değiştiriliyor (Kıyas ile aynı metin), seçilene kadar toplam "kesin değil"; İngilizce arayüzde varsayılan İngilizce yazım; karışık sütun uyarılıyor; MCP yanıtında sayi_yazimi alanı.
**Kural:** K3: sayı sütununda yazım belirsizse araç seçimini açıkça söyler, kullanıcı değiştirir, seçilene kadar toplam kesin sayılmaz; depoda ortak çözücü varken ikinci bir sayı okuyucu yazılmaz.
**Koruma:** tesvik-laboratuvari `tests/sayi-yazimi.test.mjs` (CI'da mcp klasöründe `npm test`) · ortak: yok: belirsiz yazımın sorulması davranış denetimidir, metin taramasıyla yakalanmaz; her projede kendi testi gerekir
**Türdeş:** Depoda sabit yazımla sayı okuyan öteki yerler arandı: ekip.js ve kural.js içindeki sayi yardımcısı tarif ve form değerini okur (döküm değil), dokunulmadı. Eski sayiOku kaldırıldı. Kıyas aynı soruyu zaten soruyor.
**Anahtar:** sayı yazımı, binlik, ondalık, 12,500, yerel, İngilizce, belirsiz, sayiCoz, döküm, K3
