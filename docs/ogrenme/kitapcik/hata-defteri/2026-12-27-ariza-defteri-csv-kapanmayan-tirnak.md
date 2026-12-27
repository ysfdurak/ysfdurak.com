<!-- bolum: Ürün ve iş mantığı -->
### Geçmiş kayıt dosyasındaki kapanmayan tırnak 1.001 satırı yuttu, "atlanan 0" dendi
**Etiket:** proje=ariza-defteri · tarih=2026-12-27 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** ariza-defteri, server/toplu.js (oku), server/servis.js (tanimCsvIce), yeni server/csv-denetim.js
**Ne oldu:** 3.000 satırlık dosyada 1001. satırda açılan tırnak 2001. satırda kapanınca aradaki satırlar tek hücre oldu; yanıt "okunan 1.999, yeni 1.999, atlanan 0", veritabanında 1.999 kayıt. Ön izleme (dene) de aynı sayıyı verdi. Dosya sonuna kadar kapanmayan tırnak 4 satırın 2'sini hatasız yuttu.
**Kök neden:** Ortak içe aktarma paketi 32.767 karakteri aşan hücreli satırı "atlananlar" listesine koyuyor, sunucu bu listeye bakmıyordu; açık kalan tırnak ve çok satıra yayılan hücre hiç denetlenmiyordu. "Bir satır hatalıysa hiçbiri yazılmaz" sözü yalnız çözülebilen satırlar için doğruydu.
**Nasıl yakalandı:** Zor veri turu (27 Aralık 2026): satır sayısı dosyayı üreten döngüden (3.000) biliniyordu; Python csv modülünün strict kipiyle karşılaştırıldı.
**Düzeltme:** ariza-defteri #77: yazmadan önce yapı denetimi: kapanmayan ya da çok satıra yayılan tırnak, alan sayısı fazla satır, çok uzun hücre satır numarasıyla reddedilir; alan sayısı az satır uyarıyla okunur; yanıtta dosyaSatiri ve uyarilar.
**Kural:** K4: bozuk dosya sessizce okunmaz; içe aktarma özeti her zaman tutar (okunan + atlanan = dosyadaki veri satırı) ve ayrıştırıcının "atlananlar" listesi çağıran tarafından mutlaka işlenir.
**Koruma:** ariza-defteri `tests/zor-veri.test.js` (CI: test.yml, `npm test`): alan sayısı fazla, alan sayısı az ve kapanmayan tırnak içeren dosyalar; her birinde hata ya da uyarı var, sayılar tutuyor. ortak: yok: ortak paket (ysfdurak.com sablonlar/ice-aktarma) değiştirilmedi; `tabloOku` çağıranın atlananlar'a bakması için tara.py kuralı önerildi, yazılmadı.
**Türdeş:** `tabloOku` çağrıları: toplu.js (geçmiş, üretim) ve servis.js (tanım CSV'si); üçü de aynı denetime bağlandı. Ortak paketi kullanan öteki projelerde (şablon) aynı açık olabilir, bakılmadı.
**Anahtar:** CSV, tırnak, kapanmayan tırnak, atlanan satır, uzun hücre, alan sayısı, K4, içe aktarma
