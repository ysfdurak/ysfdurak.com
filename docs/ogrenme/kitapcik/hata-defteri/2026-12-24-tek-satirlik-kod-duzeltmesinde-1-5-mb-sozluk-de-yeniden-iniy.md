<!-- bolum: Sunucu, yük ve yayın -->
### Tek satırlık kod düzeltmesinde 1,5 MB sözlük de yeniden iniyordu
**Etiket:** proje=ingilizce-ogrenme-atolyesi · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** ingilizce-ogrenme-atolyesi · `app.js`, `index.html`, `sw.js`, `_headers` (24 Aralık 2026)
**Ne oldu:** Kod ve 11.000 kelimelik sözlük aynı dosyadaydı (2,2 MB); her sürümde ikisi birden iniyordu.
**Kök neden:** Sık değişen kod ile seyrek değişen veri aynı dosyada, dolayısıyla aynı önbellek ömründe.
**Nasıl yakalandı:** Denetimde dosya boyu ve service worker listesi okundu.
**Düzeltme:** Veri `veri/kelime.js`'e taşındı (birebir aynı olduğu karşılaştırıldı). Adresinde içeriğinin parmak izi var; tarayıcı ve service worker içerik değişmedikçe yeniden istemez. Sıkıştırılmış: kod 267 KB, sözlük 468 KB (önce tek dosya 735 KB).
**Kural:** Seyrek değişen büyük veri koddan ayrı dosyada, içerik parmak izli adresle durur. Parmak izi CI'da denetlenir; yoksa kullanıcı bir yıl eski veride kalır.
**Koruma:** `ingilizce-ogrenme-atolyesi/tools/kelime-surum.mjs`, `tests/kesfet_test.py` (CI: Kontroller)
**Türdeş:** Sözlüğü `app.js`'ten okuyan dört araç yeni dosyaya bağlandı. Kıvılcım'da sözcük verisi zaten ayrı dosyada. Denetimin andığı unite-atolyesi grup dışında, bakılmadı.
**Anahtar:** önbellek, parmak izi, immutable, service worker, app.js, sözlük
