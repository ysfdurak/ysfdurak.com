<!-- bolum: Ürün ve iş mantığı -->
### Aynı ofisten dördüncü kişi oturum açamıyordu
**Etiket:** proje=diyalog-atolyesi · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** diyalog-atolyesi · `server/app.js` (`ziyaretci`, `limit`) (24 Aralık 2026)
**Ne oldu:** Günlük 3 hak IP adresine bağlıydı; aynı internet çıkışını kullanan herkes tek ziyaretçi sayılıyordu.
**Kök neden:** "Kişi" ile "bağlantı" aynı şey sayıldı. IP kötüye kullanımı sınırlar ama kişiyi ayırt etmez.
**Nasıl yakalandı:** Denetimde "ekip birlikte denerse" senaryosu sayaçla sınandı.
**Düzeltme:** Hak imzalı, rastgele kimlikli çerezle sayılır; bağlantı için ayrı tavan (`AG_GUNLUK_OTURUM`, 15). Çerezsiz ya da uydurma çerezli istemciler aynı bağlantıda tek kişidir. Dakikalık hız sınırı da kişi ve bağlantı diye ikiye ayrıldı.
**Kural:** Kullanım hakkı kişiyle, kötüye kullanım tavanı bağlantıyla sayılır; ikisi ayrı ayardır.
**Koruma:** `tests/sunucu.test.js` (DIY-03 testleri), `tests/tarayici/indir_test.py` (CI)
**Türdeş:** Aynı depoda dakikalık hız sınırı aynı hatayı taşıyordu, düzeltildi. MCP sayacı anahtara bağlı, etkilenmiyor. Öteki depolarda aranmadı.
**Anahtar:** IP sınırı, çerez, imza, ofis, NAT, hız sınırı
