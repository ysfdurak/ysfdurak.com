<!-- bolum: Ürün ve iş mantığı -->
### Masaüstü uygulaması ekran kartsız bilgisayarda eklem bulamıyor, yanlış neden söylüyordu
**Etiket:** proje=durus-ergonomi · tarih=2026-12-22 · ciddiyet=yuksek · bulan=claude · uygulanir=masaustu
**Nerede:** Duruş masaüstü, "Noktaları otomatik bul" (22 Aralık 2026)
**Ne oldu:** Uzak masaüstü ya da sanal makinede eklem bulma çalışmıyordu. İleti modelin internetten indirileceğini söylüyordu; oysa model pakette, eksik olan ekran kartı hızlandırmasıydı.
**Kök neden:** Yeni Electron, ekran kartı yoksa yazılımla çizimi izin verilmeden açmıyor. Hata yakalayan kod bütün nedenleri tek iletiye bağlamıştı. Masaüstü sürüm bugüne kadar gerçek videoyla uçtan uca çalıştırılmamıştı.
**Nasıl yakalandı:** Masaüstü sürüm gerçek kaldırma videosuyla sürülünce.
**Düzeltme:** Yazılımla çizim açıldı; yine de çalışmazsa ileti gerçek nedeni söyler (durus-ergonomi #83, masaüstü 2.0.13).
**Kural:** Masaüstü paketi, tarayıcı sürümünün testine güvenmeden kendi kabuğunda uçtan uca çalıştırılır.
**Koruma:** `durus-ergonomi/tools/e2e/masaustu-test.cjs` (Electron, TR ve EN, gerçek video → Excel), her PR'da.
**Türdeş:** yok: Electron kullanan tek proje. ShiftFlow'un penceresi 100 gerçek dosyayla sürüldü, Video Zaman Etüdü'nün Windows öz-denemesi zaten CI'da.
**Anahtar:** Electron, WebGL, sanal masaüstü, yanlış hata iletisi
