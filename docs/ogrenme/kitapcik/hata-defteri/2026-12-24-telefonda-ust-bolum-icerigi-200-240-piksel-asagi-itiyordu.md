<!-- bolum: Arayüz -->
### Telefonda üst bölüm içeriği 200-240 piksel aşağı itiyordu
**Etiket:** proje=zimmet · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** zimmet · `web/index.html`, `web/style.css`, `web/app.js` (24 Aralık 2026)
**Ne oldu:** 360 pikselde çubuk üç dört satır, altında üç satır deneme bandı; çalışan ilk ekranda altı ekipman görüyordu.
**Kök neden:** Dil ve geri bildirim düğmesi her projeye sonradan aynı yere eklendi; dar ekranda kendi satırlarını açtıkları ölçülmedi.
**Nasıl yakalandı:** 24 Aralık 2026 denetimi, 390 ve 360 piksel ölçümü.
**Düzeltme:** İkisi "⋯" menüsünde, bant tek satır: içerik çalışanda 120, amirde 157 pikselden başlar. Rol ve Çıkış çubukta kaldı.
**Kural:** Üst çubuğa öğe ekleyen iş, telefonda içeriğin başladığı yeri ölçer; ölçü duman testinde sınırlıdır.
**Koruma:** zimmet `tests/tarayici/duman_test.py`
**Türdeş:** emanet (EM-06); kalkan'da uzman rolünde menü hâlâ üç satır (dokunulmadı).
**Anahtar:** el terminali, üst çubuk, deneme bandı, telefon
