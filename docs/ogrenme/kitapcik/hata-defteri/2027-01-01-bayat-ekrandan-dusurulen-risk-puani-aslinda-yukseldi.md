<!-- bolum: Ürün ve iş mantığı -->
### Bayat ekrandan düşürülen risk puanı aslında yükseldi
**Etiket:** proje=kalkan · tarih=2027-01-01 · ciddiyet=yuksek · bulan=hoyrat-test · uygulanir=vps,worker
**Nerede:** kalkan · server/servis.js puanGuncelle, web/app.js puanFormu
**Ne oldu:** Kayıtta 45 olan risk, 540 gösteren sekmeden "düşürülünce" 270 oldu; geçmişe "Maruziyet azaldı" gerekçesiyle artış yazıldı.
**Kök neden:** Ekran kararı gördüğü değere göre veriyor, sunucu o değeri sormuyordu.
**Nasıl yakalandı:** İleri hoyrat turu (31 Aralık 2026); testi yapmayan ikinci ajan yeniden üretti.
**Düzeltme:** kalkan#93: istek görülen O/F/Ş'yi taşır; farklıysa 409 ve güncel puan. Form açık kalır, düşüş denetimi güncel puana bakar.
**Kural:** Kararı eski değere göre verilen yazma isteği o eski değeri de taşır; sunucu kayıttakiyle karşılaştırır.
**Koruma:** `kalkan/tests/kayit-guvencesi.test.js`, `kalkan/tests/tarayici/kayit_guvencesi_test.py`, `kalkan/tests/bozma.json` bayat-puan. ortak: yok: hangi alanın karara esas olduğu projeye özgü
**Türdeş:** yok: kararın yönünü (düşürme, yükseltme) ekrandaki puandan çıkaran tek yer Kalkan'ın O×F×Ş formu. Aynı kaydı bayat ekrandan ezen formlar bütün sunuculu depolarda "Tanım, atama ve risk metni bayat sekmeden geri alınıyordu" kaydında sayıldı
**Anahtar:** iki sekme, bayat ekran, puan, 409, gorulen
