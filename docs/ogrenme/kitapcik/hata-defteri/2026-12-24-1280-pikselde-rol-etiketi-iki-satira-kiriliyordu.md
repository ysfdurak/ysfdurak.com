<!-- bolum: Arayüz -->
### 1280 pikselde "Rol:" etiketi iki satıra kırılıyordu
**Etiket:** proje=kalkan · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** kalkan · `web/style.css` `.rol-kutu` (24 Aralık 2026)
**Ne oldu:** Üst çubukta "Rol" ve ":" alt alta göründü.
**Kök neden:** Esnek kutudaki kısa etiket daralınca iki noktadan önce kırılabiliyordu; menüye öğe eklendikçe yer azaldı.
**Nasıl yakalandı:** 24 Aralık 2026 denetimi, ekran görüntüsü.
**Düzeltme:** Etikete satır kırılmasın kuralı.
**Kural:** Tek sözcüklük etiket ve rozet satır kırmaz.
**Koruma:** Otomatik test yok (görsel ayrıntı); ekran görüntüsüyle bakıldı.
**Türdeş:** zimmet aynı kutuyu kullanıyor, ZIM-07 ile menüye taşındı.
**Anahtar:** satır kırılması, üst çubuk, etiket
