<!-- bolum: Ürün ve iş mantığı -->
### DÜŞEYARA ile getirilen tarih 45.823 gibi sayı görünüyordu
**Etiket:** proje=otopano · tarih=2026-12-24 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** otopano, tarayıcıda `html/src/fx.js › FX.lookup`; eklentide `excel/src/Otoformul.vba › F_Duseyara`, `Otoarac.vba` (ÇAPRAZARA ve çok sütun getirme) (24 Aralık 2026)
**Ne oldu:** Formül aracı açılınca önerilen ilk sütun tarihti; önizleme 45.823 yazıyor, inen Excel'de sütun Genel biçimli çıkıyordu. Eklentide de aynı.
**Kök neden:** Tarih Excel'de sayıdır, görünüşünü biçim verir. Araç değeri getiriyor, kaynak sütunun biçimini taşımıyordu.
**Nasıl yakalandı:** Portföy denetiminde araç ilk açılış hâliyle denendi. Testler değeri LibreOffice ile karşılaştırıyordu, görünen yazıya bakmıyordu.
**Düzeltme:** Biçim getirilen sütundan alınıyor. Eklentide `LookupFmt` üç komutta kullanılıyor.
**Kural:** Başka sütundan değer getiren her işlem biçimi de getirir. Test, hücrenin değerine ek olarak ekranda görünen yazısına da bakar.
**Koruma:** `html/test/tarih_ve_etiket.js`, `excel/test/ar/duseyara.py` (ikisi de CI'da; düzeltmeden önce kırmızı).
**Türdeş:** Eklentide `NewColumn` çağrılarının hepsine bakıldı; değer getiren üç yer düzeltildi. Gerçek Excel'de denenmedi.
**Anahtar:** DÜŞEYARA, tarih, seri numarası, hücre biçimi, 45823
