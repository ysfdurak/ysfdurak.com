<!-- bolum: Güvenlik ve gizlilik -->
### Kullanım hakkı iş yapılmadan düşünce tek kişi siteyi herkese kapattı
**Etiket:** proje=diyalog-atolyesi · tarih=2026-12-24 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** diyalog-atolyesi · `src/cekirdek/oturum.js`, `server/app.js` (`limit`), `server/gercek-ip.js` (24 Aralık 2026)
**Ne oldu:** 10 IPv6 adresiyle 30 oturum 0,06 saniyede açıldı, soru sorulmadı; sonraki ziyaretçi "site genelindeki hak doldu" gördü.
**Kök neden:** Hak oturum açılırken düşüyordu, para ise ilk soruda harcanıyor. Ayrıca IPv6 tam adresle sayılıyordu; bir ev bağlantısı /64 bloğunda sınırsız adres üretebilir.
**Nasıl yakalandı:** Siber güvenlik gözüyle denetimde, yerelde sahte modelle.
**Düzeltme:** Hak ilk soruda, model çağrısından önce ve oturum başına bir kez düşer. IPv6 /64 bloğuna indirgenir. Yer dolunca en eski boş oturum kapatılır.
**Kural:** Sayaç, kaynağın harcandığı adımda ve harcamadan hemen önce düşer. IP ile sayan her sınır IPv6'da /64 bloğunu sayar.
**Koruma:** `tests/sunucu.test.js` ("DIY-02" testleri), `tests/gercek-ip.test.js`, `tests/cekirdek.test.js` (npm test)
**Türdeş:** Aynı `gercek-ip` dosyasının bulunduğu depolar adla tarandı: ariza-defteri, destek-merkezi, kalkan, nabiz, emanet, nabiz-analiz ve ysfdurak.com `sablonlar/python-servis`. Oralarda /64 kuralının gerekip gerekmediğine bakılmadı, düzeltme yapılmadı (bu işin sınırı dışında).
**Anahtar:** kullanım hakkı, günlük sınır, IPv6, /64, hizmet engelleme, sayaç
