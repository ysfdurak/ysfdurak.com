<!-- bolum: Ürün ve iş mantığı -->
### Aydınlatma değerleri "2021" diye yazılıp eski baskıdan kalmıştı (Duruş, site)
**Etiket:** proje=durus-ergonomi,ysfdurak.com · tarih=2026-12-29 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** durus-ergonomi `LUX` tablosu ve `tools/lux-kontrol.mjs`; ysfdurak.com `public/js/hesaplayicilar.js`, aydınlatma rehberi (TR/EN) ve indirilen form.
**Ne oldu:** Yükleme rampasına 150 lx, paketlemede düzgünlüğe 0,60 deniyordu. EN 12464-1:2021'de rampa 200 lx, paketleme 0,50; raf arası koridor 150 ve açık stok 200 lx ayrı satır. Rehberin kaynakçası 2021 baskısını gösteriyordu. 150–199 lx ölçen rampa "yeterli" çıkıyordu.
**Kök neden:** Değerler ikincil kaynaklardan alındı, baskı yılı ayrıca doğrulanmadı. Denetim betiği aynı eski değerleri beklediği için yeşildi: beklenti kaynaktan değil programdan yazılmıştı.
**Nasıl yakalandı:** Henüz kaynakla karşılaştırılmamış yöntemler tek tek taranırken.
**Düzeltme:** durus-ergonomi #107 (sürüm 2.0.25) ve sitedeki rehber, hesaplayıcı, form.
**Kural:** Standart değeri yazılırken baskı yılı ile değerin aynı baskıdan geldiği en az iki kaynakta görülür; denetim betiğinin beklentisi kaynaktan yazılır ve yanında kaynağın yılı durur.
**Koruma:** `durus-ergonomi/tools/lux-kontrol.mjs` 2021 değerlerini, sitede `scripts/hesaplayicilar.test.mjs` ve `scripts/test_rehber_formlari.py` aynı tabloyu bekler. ortak: yok: standardın yeni baskısı otomatik izlenemez; haftalık güncellik radarı bakar.
**Türdeş:** ISO 7243 (2017) ve OCRA (2011 güncellemesi, ISO 11228-3:2026) aynı gün bakıldı; OCRA'nın güncel hesabı #107'de eklendi.
**Anahtar:** lüks, EN 12464-1, baskı, standart, rampa, düzgünlük
