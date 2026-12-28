<!-- bolum: Ürün ve iş mantığı -->
### Yordam parametresi tablo sütunu gibi gösterildi; aynı adda veritabanının kuralı tek başına yetmedi
**Etiket:** proje=sorgu-haritasi · tarih=2026-12-28 · ciddiyet=yuksek · bulan=claude · uygulanir=statik
**Nerede:** sorgu-haritasi, `web/js/parser.js` (`degiskenAlanlari`, `atananlar`, `AYNI_AD`), `web/js/analyze.js`
**Ne oldu:** `s.tutar * p_oran` için köken `satis.p_oran` diye uyarısız yazıldı. Düzeltme sırasında üç yeni açık çıktı: MySQL'de `END$$` sonrası ad sonraki sorguya sızdı; BigQuery'de aynı ad kuralı belgesiz bırakıldı; veritabanının "sütun kazanır" kuralı tabloda öyle bir sütun olmasa da işletildi (`WHERE year = y`).
**Kök neden:** Okuyucu yalnız `@p` yazımını değişken biliyordu. "Aynı adda sütun kazanır" kuralı, o adda bir sütunun gerçekten var olduğunu varsayar; şema yoksa bu bilinmez.
**Nasıl yakalandı:** Yapan ve ölçen ayrı ajanlardı; her tur yeni yazılmış örneklerle ve 318 gerçek yordam tek tek okunarak ölçüldü.
**Düzeltme:** sorgu-haritasi #83 (0.9.0): kapsam yordam ve bloktur; kural BigQuery, Oracle, Databricks ve MySQL'in resmî belgesinden, PostgreSQL'de çalıştırılarak alındı; öneksiz ad başka sütunla karşılaştırılıyorsa değişken, yalnız sabitle karşılaştırılıyorsa sütun sayılır. Kesin olmayan her karar ekranda yazar.
**Kural:** Belgeden alınan kural uygulanmadan önce önkoşulu yazılır (burada: o adda sütun var) ve önkoşul bilinmiyorsa karar kullanıcıya söylenir.
**Koruma:** sorgu-haritasi `tests/yordam-degiskeni.test.mjs` ve `tests/altin` (her PR'da ana dalla yarış). ortak: yok: kural bu okuyucuya özgü.
**Türdeş:** Kesit SQL'in okuyucusuna bakılmadı; öteki projelerde yordam okuyan kod yok.
**Anahtar:** parametre, değişken, sütun, yordam, BigQuery, Oracle, MySQL, END$$, aynı ad, öncelik
