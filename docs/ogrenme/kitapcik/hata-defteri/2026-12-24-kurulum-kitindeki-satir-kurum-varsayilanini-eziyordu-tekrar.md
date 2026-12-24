<!-- bolum: Sunucu, yük ve yayın -->
### Kurulum kitindeki satır kurum varsayılanını eziyordu (tekrar)
**Etiket:** proje=emanet,zimmet,kalkan,ariza-defteri,diyalog-atolyesi,pusula-is-takip,termin-olasiligi,nabiz-analiz · tarih=2026-12-24 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** Kitlerin docker-compose ve nginx örneği (24 Aralık 2026)
**Ne oldu:** Kod kurumda 400/3000 istek sınırı kullanıyordu ama kitteki 40/300 satırı onu eziyordu. nginx örneği istemci adresini iletmediği için bütün depo tek adres sayılıyor, sabah girişinde sınır herkese birden doluyordu.
**Kök neden:** Kit dosyası bir kez yazılmış, sonraki varsayılan değişiklikleri ona işlenmemişti. Testler kodu deniyor, kitin dosyasını okumuyordu.
**Nasıl yakalandı:** Kit dosyası ile kod varsayılanı yan yana okununca.
**Düzeltme:** Sınırlar kurum büyüklüğüne çekildi; nginx örneklerine X-Forwarded-For eklendi.
**Kural:** Kitte yazan ayar koddaki varsayılanla aynı testte okunur. Paylaşılan ağda sınır 1.000 kişiye göre hesaplanır.
**Koruma:** `emanet` tests/test_toplu_cihaz_vardiya.py kitin gerçek dosyasını okur; öteki depolarda dosya denetimi henüz yok, `tara.py` kuralı adayı.
**Türdeş:** Sekiz depoda en az bir satır düzeltildi (istek sınırı ya da nginx).
**Anahtar:** kurum kiti, istek sınırı, nginx, X-Forwarded-For, NAT
