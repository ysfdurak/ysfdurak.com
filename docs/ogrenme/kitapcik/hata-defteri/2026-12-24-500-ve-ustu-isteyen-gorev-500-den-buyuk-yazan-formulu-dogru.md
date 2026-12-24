<!-- bolum: Ürün ve iş mantığı -->
### "500 ve üstü" isteyen görev "500'den büyük" yazan formülü doğru sayıyordu
**Etiket:** proje=kesit-excel · tarih=2026-12-24 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** kesit-excel, `docs/motor/denetci.js` (gizli kopya) (24 Aralık 2026)
**Ne oldu:** Eşitliği bozulmuş 9 formül (8 görev) "Doğru" aldı. Ters yönde (`>` yerine `>=`) ve makroda (m14-d4/e1) da aynı açık vardı.
**Kök neden:** Gizli kopya sayıları rastgele değiştiriyor; tam eşiğe denk gelen satır çoğu zaman yok. Testler yalnız doğru cevabın geçtiğini sınıyordu.
**Nasıl yakalandı:** Çözümlerdeki `>=`/`<=` işaretleri bozulup denetçiye verildi.
**Düzeltme:** `docs/motor/esik.js` eşiği çözüm formülünden okur, gizli kopyanın bazı satırlarını tam eşiğe eşitler. Makroda görev yazarı `esikler` ile verir.
**Kural:** Bir denetçinin testi, doğru cevabın geçtiği kadar en sık yanlış cevabın kaldığını da sınar (işaret bozma). Eşik yalnız tam yazılabilen sayılarda denenir; doğru ama başka yazılmış formül de testte tutulur.
**Koruma:** kesit-excel `tests/esik.test.mjs` (84 bozma, 385 çözüm, 8 eşdeğer yazım)
**Türdeş:** kesit-excel koşullu biçim görevleri (2 deneme, ikisi de zaten reddediliyordu), makro (1 açık, düzeltildi). kesit-sql ve kesit-python bu işte denenmedi.
**Anahtar:** sınır değeri, eşik, büyük eşit, gizli varyant, mutasyon testi, prim
