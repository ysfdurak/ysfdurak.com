<!-- bolum: Ürün ve iş mantığı -->
### Depo verisinde mola görünmüyordu, iş vardiya bitimini aşıyordu
**Etiket:** proje=sentetik-veri-atolyesi · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** sentetik-veri-atolyesi, `web/js/senaryolar/depo.js` ve `depo-intl.js`, toplama_gorevi saatleri (24 Aralık 2026)
**Ne oldu:** 30 dakikalık mola kapasiteden düşülüyordu ama saatlere yazılmıyordu: kişi-günlerin neredeyse hiçbirinde yemek boşluğu yoktu, öğlen toplama düşmüyordu. Türkiye'de sabah vardiyasının Büyük'te 1.221 kişi-gününden 165'inde 16.00'dan sonra da görev başlıyordu.
**Kök neden:** Mola yalnız toplam süreye uygulanmış bir sayıydı, zaman çizelgesinde yeri yoktu. Satır arası yürüme de kapasite hesabında yoktu; yoğun günde iş vardiyaya sığmıyor, düşülen mola süresi bu taşmayı gizliyordu.
**Nasıl yakalandı:** Denetimde üretilen veri SQL ile kişi-gün boşluğuna göre ölçüldü. Taşma, mola gerçekten eklenince satır sayısının %4 düşmesinden anlaşıldı.
**Düzeltme:** Ortak `depo-ortak.js`: kişi başına bir yemek ve iki çay molası, üç gruba kaydırmalı; eldeki sipariş bitince başlar. Yoğun günde yürüme kısalır, vardiya bitince görev başlamaz. 0.8.0.
**Kural:** Süreden düşülen her şey (mola, hazırlık, taşıma) zaman damgalarında da görünmeli; toplam doğru diye çizelge doğru sayılmaz.
**Koruma:** `tests/depo-mola-rota.test.mjs` (önce kırmızı: yemek boşluğu payı 0,00)
**Türdeş:** International deposu aynı hatayı taşıyordu, aynı işte düzeldi. Bulgunun andığı warehouse-decision-lab'de mola toplam süreye katılıyor (metin aramasıyla görüldü); saatlere dağılıp dağılmadığına bakılmadı.
**Anahtar:** mola, vardiya, sentetik veri, saatlik dağılım, kapasite, taşma
