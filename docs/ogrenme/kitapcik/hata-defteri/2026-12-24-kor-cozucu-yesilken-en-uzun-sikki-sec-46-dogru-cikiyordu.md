<!-- bolum: Belge ve içerik doğruluğu -->
### Kör çözücü yeşilken "en uzun şıkkı seç" %46 doğru çıkıyordu
**Etiket:** proje=unite-atolyesi · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** unite-atolyesi · `icerik/sik/`, `testler/soru_denetimi.cjs` (24 Aralık 2026)
**Ne oldu:** Algoritmalar'da %46, Yapay Zekâya Giriş'te %45 (şans %20). Test "biçiminden çözülemiyor" yazıyordu.
**Kök neden:** Denetim bütün soruların ortalamasına bakıyordu; kısa şıklı sorular uzun şıklılardaki kusuru örtüyordu. İleti de gerçek oranı söylemiyordu.
**Nasıl yakalandı:** 24 Aralık 2026 denetimi: yalnız en uzun şıkkı 25 harf ve üstü sorular ayrı sayılarak.
**Düzeltme:** Beş kitapta yanlış şıklar yeniden yazıldı (%24-27); doğruya dokunulmadı. *İlk düzeltme eksikti:** Her soruda tek yanlış şık uzatılınca doğru, %44-46 ikinci en uzun oldu: ipucu yer değiştirdi, denetim yeşil kaldı. Boylar beş sıraya dağıtıldı (en çok %32). Denetim bu oranı da ölçüyor, iletide yazıyor.
**Kural:** Bir ölçü düzeltilince komşu ölçüye de bakılır (en uzun düşünce ikinci en uzun). Soru denetiminde en uzun şık oranı, uzun şıklı sorularda ayrıca ölçülür; "PASS" cümlesi ölçülmeyen şeyi iddia etmez.
**Koruma:** unite-atolyesi `testler/soru_denetimi.cjs` (UZUN ve SIRA sınırları)
**Türdeş:** Aynı depodaki beş kitap ölçüldü ve düzeltildi. kesit-* depolarında ikinci en uzun şık bakılmadı.
**Anahtar:** şık uzunluğu, en uzun şık, kör çözücü, soru kalitesi
