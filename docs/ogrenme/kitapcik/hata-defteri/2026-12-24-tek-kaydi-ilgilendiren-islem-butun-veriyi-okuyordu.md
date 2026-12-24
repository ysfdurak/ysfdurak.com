<!-- bolum: Sunucu, yük ve yayın -->
### Tek kaydı ilgilendiren işlem bütün veriyi okuyordu
**Etiket:** proje=ivme-oneri-kaizen,destek-merkezi,kalkan · tarih=2026-12-24 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** İvme işlemleri, Destek durum isteği, Kalkan Kontroller (24 Aralık 2026)
**Ne oldu:** İvme'de tek yorum 10.000 öneriyi okuyordu (2-4 sn, 6 kişide 1,6 GB). Destek dakikada bir 7-15 MB indiriyordu. Kalkan Kontroller ekranı 1.000 ekipmanda sunucuyu 14 sn kilitliyordu.
**Kök neden:** Küçük veriyle yazılan "hepsini oku, içinde bul" kalıbı; döngü içinde bütün listeyi yeniden süzen kod.
**Nasıl yakalandı:** Bir yıllık veri (10-30 bin satır) ile ölçülünce.
**Düzeltme:** İşlem yalnız ilgili satırı okur, liste eşlemesi bir kez kurulur, değişmeyen veri yeniden inmez.
**Kural:** Yeni işlem bir yıllık veriyle ölçülür. Süre kayıt sayısıyla büyüyorsa nedeni yazılır ya da düzeltilir.
**Koruma:** `ivme-oneri-kaizen` tests/tek-oneri.test.ts, `kalkan` tests/kontroller-buyuk.test.js.
**Türdeş:** Destek yönetici durumu yılda yaklaşık 10 MB büyür; üç yıldan sonra sunucu tarafı sayfalama gerekir (açık).
**Anahtar:** karesel döngü, bir yıllık veri, bellek, 10 bin satır
