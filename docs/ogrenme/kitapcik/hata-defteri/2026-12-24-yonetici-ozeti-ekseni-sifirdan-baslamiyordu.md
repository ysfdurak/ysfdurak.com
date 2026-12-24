<!-- bolum: Arayüz -->
### Yönetici özetinde sütunlar tutarla orantılı değildi, oran anlamsızdı (tekrar)
**Etiket:** proje=butce-sapmasi-rapor-otomasyonu, otopano · tarih=2026-12-24 · ciddiyet=orta · bulan=kullanici · uygulanir=hepsi
**Nerede:** Bütçe Sapma ve Otopano yönetici özetleri (24 Aralık 2026)
**Ne oldu:** Bütçe'de 358 mn'lik sütun, 393 mn'nin üçte biri boyundaydı. Cümle "Sayım bütçeyi aştı" derken kalem tablosu "Yok" yazıyordu. Otopano, ciro raporunda "Adet / Ciro %0,1" oranını öne çıkarıyor, notları ve hedef kutusunu sayılardan önce gösteriyordu.
**Kök neden:** Değer ekseni silinince ölçeği Excel'e kalıyor; Excel yakın değerlerde sıfırdan başlatmıyor. Oran kuralı iki sayının birlikte artmasına bakıyor, birinin para olduğuna bakmıyordu.
**Nasıl yakalandı:** Kullanıcı özetlerin iyi durup durmadığını sorunca dosyalar görüntüye çevrilip bakıldı. Dünkü yeniden çizimin testi yalnız etiket var mı diye soruyordu.
**Düzeltme:** Bütçe #76: sütunlar sıfırdan başlar, eşik aşan kalem yoksa açıkça yazar. Otopano #29: para ölçüsünde adet başına tutar, doğal cümle, kartlar cümlenin hemen altında.
**Kural:** Değer ekseni gizlenen sütun grafikte alt sınır 0 yazılır. Özetteki her oranın birimi okunduğunda anlamlı olmalı; para ile adet arasında yüzde verilmez.
**Koruma:** `butce-sapmasi-rapor-otomasyonu/python/tests/test_analiz.py` (sütun ekseni sıfırdan) ve `otopano/html/test/ozet_gorunum.js` (para ölçüsünde adet başına tutar, çizgide etiket).
**Türdeş:** Bütçe'nin Python, Power Query ve makro üreticileri birlikte düzeltildi; Otopano'da web ve eklenti birlikte. Aynı eksen hatası Otopano'nun Excel çubuklarında da vardı, #29'da düzeltildi; işaret değiştirebilen fark grafiği serbest bırakıldı.
**Anahtar:** yönetici özeti, eksen, sıfırdan başlamayan sütun, anlamsız oran, Excel grafiği
