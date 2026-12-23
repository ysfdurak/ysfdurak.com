<!-- bolum: Ürün ve iş mantığı -->
### Ölçeklenen sayılar tek tek doğruydu, toplamları kayıyordu
**Etiket:** proje=sirdas · tarih=2026-12-23 · ciddiyet=yuksek · bulan=kullanici · uygulanir=hepsi
**Nerede:** Sırdaş 1.3.8 çekirdeği, sayı ölçekleme; web, eklenti ve MCP (23 Aralık 2026)
**Ne oldu:** 84.711 satırda miktar toplamı 642.281 yerine 642.298,6 geri açılıyordu. Yapay zekânın eklediği kayıt sayısı da rastlantıyla maskeli bir sayıya eşitse sessizce bölünüyordu.
**Kök neden:** Maskeli sayı iki hane fazlasına yuvarlanıyordu; fark hücrede görünmüyor, toplamda birikiyordu. Testler hücreye bakıyor, büyük tablonun toplamına bakmıyordu.
**Nasıl yakalandı:** Kullanıcı "küçük veriyle, tek sütunla deniyorsun, bir yerde sapıtıyor mu görmek lazım" dedi; bütün sütunlar maskelenip özetler bağımsız hesapla karşılaştırıldı.
**Düzeltme:** Gerçek sayı yuvarlanmadan çarpılır; çoğu eşleşmeyen tam sayı sütununa dokunulmaz, listelenir (sirdas #60).
**Kural:** Sayı dönüştüren araç yalnız hücreyle değil, on binlerce satırın toplamı ve grup toplamıyla sınanır.
**Koruma:** `sirdas/mcp/buyuk-veri.test.mjs` (12.000 satır, özet tablo), her PR'da.
**Türdeş:** yok: sayıyı gizli katsayıyla çarpıp geri çeviren başka proje yok.
**Anahtar:** yuvarlama, birikme, toplam, ölçekleme, büyük veri, Sırdaş
