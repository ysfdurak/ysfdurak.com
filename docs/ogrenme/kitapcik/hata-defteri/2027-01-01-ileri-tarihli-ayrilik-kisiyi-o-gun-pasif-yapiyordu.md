<!-- bolum: Ürün ve iş mantığı -->
### İleri tarihli ayrılık kişiyi o gün pasif yapıyordu
**Etiket:** proje=emanet · tarih=2027-01-01 · ciddiyet=orta · bulan=hoyrat-test · uygulanir=vps,worker
**Nerede:** emanet/degisim.py `kisi_ayrildi`
**Ne oldu:** Son günü gelecek ay yazılan kişi hemen listeden çıktı, hesabı kapandı.
**Kök neden:** Tarihin yalnız biçimi denetleniyordu.
**Nasıl yakalandı:** İleri hoyrat turu (31 Aralık 2026); testi yapmayan ikinci ajan yeniden üretti.
**Düzeltme:** emanet#122: gelecek tarih reddedilir, devre yönlendirilir.
**Kural:** Etkisi hemen olan işlem ileri tarih kabul etmez; ya o güne planlar ya da reddedip doğru yolu söyler.
**Koruma:** `emanet/tests/test_kalan_ocak.py`, `emanet/tests/bozma.json` S07
**Türdeş:** yok: ayrılış tarihini yazınca hesabı kapatan akış yalnız Emanet'te; Arıza Defteri ayrılış tarihini kaydın günüyle karşılaştırır, Destek Merkezi kişinin çalıştığı tarih aralığını tutar
**Anahtar:** ileri tarih, ayrılış, devir
