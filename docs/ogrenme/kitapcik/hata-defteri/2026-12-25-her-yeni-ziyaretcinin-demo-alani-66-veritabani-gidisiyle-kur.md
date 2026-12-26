<!-- bolum: Sunucu, yük ve yayın -->
### Her yeni ziyaretçinin demo alanı 66 veritabanı gidişiyle kuruluyordu, 1000 kişide %17 hata
**Etiket:** proje=aday_atolyesi · tarih=2026-12-25 · ciddiyet=yuksek · bulan=yuk-testi · uygulanir=worker
**Nerede:** `server/vitrin.mjs` (`seed`), `server/pilot-service.mjs`, `db/schema.ts`; koşu 51712895048
**Ne oldu:** Aday Atölyesi'nin kendi gece yük testinde iki denemede de isteklerin %16-17'si hata verdi, ilk istek (`op:me`) p95 30 sn'de zaman aşımına uğradı. Önceki gecenin yeşil koşusunda da p95 5,9 sn'ydi; sabah özeti yalnız ortak yük testi ile Pusula'yı okuduğu için kırmızı akşama kadar görülmedi.
**Kök neden:** Örnek kayıtlar uygulamanın kendi uçlarından tek tek açılıyordu (60 gidiş); #98 ve #100 her isteğe bir ayar sorgusu ekleyince 66 oldu. Teslim tablosunda kişiye göre dizin yoktu, her kurulum bütün teslimleri tarıyor, süre alan sayısıyla büyüyordu.
**Nasıl yakalandı:** Açık PR'lar ve ana dalların kırmızı iş akışları bütün depolarda taranınca.
**Düzeltme:** aday_atolyesi#103: kurulum tek `db.batch` işleminde (66 → 5 gidiş), kişi ve değerlendirici dizinleri, ayar yalnız gereken uçta. Aynı yük testinde `op:me` p95 97 ms, hata 0.
**Kural:** Örnek veri kurulumu ziyaretçinin ilk isteğinde koşuyorsa toplu yazılır ve gidiş sayısı bütçeye bağlanır. Yeşil ama sınıra yakın ölçüm de okunur. Günlük tarama yalnız bilinen koşulara değil bütün ana dalların kırmızısına bakar.
**Koruma:** aday_atolyesi `tests/check-vitrin-kurulum.mjs` (`npm test`): gidiş bütçesi, alan sayısıyla büyümeme, tam tarama yok, satırlar gerçek uçlarla aynı.
**Türdeş:** Sorgu bütçesi şablonu (`sablonlar/sorgu-butcesi`) sunuculu projelere bugün girdi; Aday D1 kullandığı için kendi testini taşıyor.
**Anahtar:** yük testi, D1, batch, dizin, demo alanı, seed, sorgu bütçesi, aday atölyesi
