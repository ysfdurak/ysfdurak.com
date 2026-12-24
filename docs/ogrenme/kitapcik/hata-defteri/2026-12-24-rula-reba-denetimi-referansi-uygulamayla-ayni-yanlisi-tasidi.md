<!-- bolum: Ürün ve iş mantığı -->
### RULA/REBA denetimi, referansı uygulamayla aynı yanlışı taşıdığı için yeşildi
**Etiket:** proje=durus-ergonomi · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** durus-ergonomi · `tools/e2e/puan-karsilastir.mjs`, `referans.mjs` (24 Aralık 2026)
**Ne oldu:** 20.000 rastgele duruşta fark 0 yazıyordu, oysa RULA Tablo A'da bir hücre yanlıştı.
**Kök neden:** Referans tablo bağımsız bir yayından alınmamıştı; rastgele deneme de formdaki bazı işaretleri hiç denemiyordu.
**Nasıl yakalandı:** 24 Aralık 2026 denetimi.
**Düzeltme:** Altı tablonun 512 hücresi yayımlanmış tablolarla karşılaştırılıyor (RULA: Ergonautas, UPV; REBA: INSST NTP 601). Denemeye formdaki her işaret katıldı.
**Kural:** Doğrulama verisi yayından alınır, kaynağı ve erişim tarihi dosyada yazar; uygulamadan ya da aynı elden kopya referans sayılmaz.
**Koruma:** `durus-ergonomi/tools/e2e/tablo-karsilastir.mjs` (eski yanlış hücre geri konunca kırmızı), `puan-karsilastir.mjs`
**Türdeş:** Kesit İstatistik ve İş Etüdü'nün referans testlerine bakılmadı.
**Anahtar:** RULA, REBA, tablo, referans, yanlış yeşil, bağımsız kaynak
