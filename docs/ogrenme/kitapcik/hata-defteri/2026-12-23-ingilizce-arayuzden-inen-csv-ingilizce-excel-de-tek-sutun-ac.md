<!-- bolum: Ürün ve iş mantığı -->
### İngilizce arayüzden inen CSV İngilizce Excel'de tek sütun açılıyordu
**Etiket:** proje=zimmet, nabiz, ariza-defteri, kalkan, emanet, termin-olasiligi, ivme-oneri-kaizen, otopano · tarih=2026-12-22 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** Sekiz projenin CSV dışa aktarımı (22 Aralık 2026)
**Ne oldu:** İngilizce ekrandan inen dosyada ayraç noktalı virgül, ondalık virgüldü. İngilizce Excel bunu tek sütun açar, sayıları metin yapar.
**Kök neden:** CSV yazıcısı Türkçe Excel'e göre yazılmıştı; dil yalnız başlıkları çeviriyordu. Dört projede aynı şablonun kopyası vardı.
**Nasıl yakalandı:** İndirilen dosyalar İngilizce ayarla açılınca.
**Düzeltme:** Yazıcı dili alır: İngilizcede virgül ve nokta (şablon `sablonlar/kurum-paketi/node/csv.js`; zimmet #65, nabiz #87, ariza-defteri #62, kalkan #65, emanet #83, termin-olasiligi #53, ivme-oneri-kaizen #111, otopano #10).
**Kural:** Dil, dosyanın metni kadar biçimini de belirler: ayraç, ondalık, tarih ve dosya adı.
**Koruma:** `sablonlar/kurum-paketi/test/paket.test.mjs` ve kopyalarda `zimmet/tests/csv.test.js`; kopya ayrılırsa `tara.py` → `kopya-sapma`.
**Türdeş:** CSV veren bütün projelere bakıldı; Teşvik Laboratuvarı, Kıyas ve ShiftFlow zaten dile göre yazıyordu.
**Anahtar:** CSV, noktalı virgül, İngilizce Excel, dışa aktarma
