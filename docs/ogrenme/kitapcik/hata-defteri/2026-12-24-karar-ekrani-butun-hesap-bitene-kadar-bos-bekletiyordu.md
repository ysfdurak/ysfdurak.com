<!-- bolum: Arayüz -->
### Karar ekranı bütün hesap bitene kadar boş bekletiyordu
**Etiket:** proje=sorter-studio · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** sorter-studio · `src/arayuz-karar.js` `krHesapla()` (24 Aralık 2026)
**Ne oldu:** Tek tıkla 34 sn beklendi. Ayrıca hesap sürerken hızlı plan değişirse eski sonuç yeni girdinin sonucu sayılıyordu.
**Kök neden:** Ekran yedi adımın hepsinden sonra bir kez çiziliyordu; sonucun anahtarı hesabın sonunda alınıyordu.
**Nasıl yakalandı:** 24 Aralık 2026 denetimi, süre ölçümü. Anahtar hatası düzeltme sırasında kod okunurken görüldü.
**Düzeltme:** Hüküm ve para tablosu ilk beş adımdan sonra gelir; pik gün, arıza, belirsizlik, haritalar kendi kartını doldurur. Bitene kadar "İlk sonuç" yazar, rapor inmez. Anahtar başta alınır.
**Kural:** Uzun hesapta karar veren sayı önce gösterilir ve eksik olduğu söylenir. Sonucun hangi girdiye ait olduğu hesap başlarken yazılır.
**Koruma:** sorter-studio `test/ekran.py` (ilk hüküm, yarım rapor, yazılan değer durur)
**Türdeş:** warehouse-decision-lab karar haritası parça parça koşuyor ve durdurulabiliyor; dokunulmadı.
**Anahtar:** yavaş, bekleme, kısmi sonuç, bayat sonuç, ilk hüküm
