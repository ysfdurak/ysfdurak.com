<!-- bolum: Arayüz -->
### Nabız Analiz'in değişen yöntem metni Nabız'ın İngilizcesinde Türkçe göründü
**Etiket:** proje=nabiz · tarih=2026-12-29 · ciddiyet=orta · bulan=ci-test · uygulanir=vps
**Nerede:** nabiz-analiz `analiz/servis.py` (`yontem`), nabiz `i18n.json` ve `web/i18n-en.js`
**Ne oldu:** Nabız Analiz 0.2.1 güven aralığının açıklamasını değiştirdi. Nabız bu cümleyi kendi kataloğundan çeviriyor; yeni cümle katalogda olmadığı için İngilizce Bakım ekranında Türkçe kaldı.
**Kök neden:** İki deponun paylaştığı metin yalnız birinde değiştirildi. Nabız Analiz'in CI'ı Nabız kataloğunu bilmiyor; uyumu denetleyen test Nabız'da ve ancak Nabız'da PR açılınca ya da haftalık koşunca çalışıyor.
**Nasıl yakalandı:** Nabız'ın başka bir PR'ında üç servisli duman testi (`tests/tarayici`) kırmızı oldu.
**Düzeltme:** nabiz: yeni cümle kataloğa eklendi, eski sürümün cümlesi de duruyor.
**Kural:** Başka projenin çevirdiği metni değiştirmeden önce o projenin kataloğu güncellenir.
**Koruma:** `nabiz-analiz/tests/test_yontem_metni.py` (CI: `python -m pytest`): metin Nabız'dakinden ayrılırsa kırmızı ve ne yapılacağını yazar. ortak: yok: paylaşılan metin yalnız bu ikilide.
**Türdeş:** Nabız `i18n.json` içindeki öteki dış metinler (Arıza Defteri kataloğu) bu sürümde değişmedi; duman testinde yalnız bu cümle çıktı.
**Anahtar:** Nabız, Nabız Analiz, i18n, harici_metin, yontem, İngilizce, Crow
