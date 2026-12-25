<!-- bolum: Ürün ve iş mantığı -->
### Yazım hatalı dört ileri tarih panonun ana kartlarını boşalttı
**Etiket:** proje=otopano · tarih=2026-12-25 · ciddiyet=orta · bulan=claude · uygulanir=statik
**Nerede:** otopano 1.2.0 tarayıcı sürümü · Pano ana kartları (`html/src/app.js`, kart dönemi seçimi) ve Veri kontrolü
**Ne oldu:** İçine bilinen kusurlar ekilmiş 3.025 satırlık satış dosyasında 4 satırın tarihi 2062 yazıldı (2026 yerine). Panonun ilk kartı "Tutar · 2061: 0", ikincisi "Adet · 2061: boş" oldu; yıllık grafik 2062'ye kadar uzadı. Özet toparladı ama açıklaması okunmuyor: "2062 Ç1 henüz tamamlanmadığı için özet 2061 Ç4 üzerinden. 2061 Ç4 için Tutar yazılmamış; özet 2026 Ç4 üzerinden." Veri kontrolü bu dört satırı bulgu olarak göstermedi. Aynı dosyada 5 eksi adet ve 12 boş adet de bildirilmedi.
**Kök neden:** Aykırı değer denetimi yalnız sayı sütunlarına bakıyor; tarih sütununda öteki değerlerden on yıllarca uzak birkaç satır aranmıyor. Pano "son dönem"i en büyük tarihten hesaplıyor.
**Nasıl yakalandı:** Elle; kusur ekilmiş dosyayla (`kusurlu_satis.xlsx`: 25 tekrar satır, 3 farklı yazım, 6 yüz katı tutar, 4 ileri tarih, 5 eksi adet, 8 bozuk müşteri kodu, listede olmayan 5 müşteri). Ekilenlerden tekrar satırlar, farklı yazımlar, aykırı tutarların 5'i ve listede olmayan müşteriler bulundu.
**Düzeltme:** Açık (25 Aralık 2026). Öneri: tarih sütununda geri kalanından yıllarca kopuk, sütunun %1'inden az satır aykırı sayılsın ve sayı aykırıları gibi bildirilip hesaba katılmasın; eksi ve boş değer sayısı veri kontrolünde yazsın.
**Kural:** Aykırı değer yalnız sayıda aranmaz; tek bir yazım hatalı tarih bütün dönem hesabını kaydırır.
**Koruma:** yok: düzeltme henüz yapılmadı. Düzeltmeyle birlikte otopano `html/test` altına kusur ekilmiş dosya ve beklenen bulgu sayıları eklenecek.
**Türdeş:** yok: henüz aranmadı. Tarihe göre "son dönem" hesaplayan Bütçe Sapma, Kıyas ve Nabız Analiz düzeltme işinde aynı dosyayla denenecek.
**Anahtar:** ileri tarih, yazım hatası, aykırı tarih, son dönem, pano kartı, veri kontrolü, eksi değer, Otopano
