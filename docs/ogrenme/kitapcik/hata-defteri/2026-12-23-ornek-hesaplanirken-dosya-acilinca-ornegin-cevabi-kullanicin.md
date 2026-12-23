<!-- bolum: Ürün ve iş mantığı -->
### Örnek hesaplanırken dosya açılınca örneğin cevabı kullanıcının verisinin altında kaldı
**Etiket:** proje=sirdas · tarih=2026-12-22 · ciddiyet=yuksek · bulan=claude · uygulanir=statik
**Nerede:** Sırdaş, açılış (22 Aralık 2026)
**Ne oldu:** Sayfa açılır açılmaz dosya seçen kişide geç biten örnek hesabı ekrana yazılıyor, örnek cevap kendi dosyasınınmış gibi duruyordu.
**Kök neden:** Açılıştaki örnek eşzamansız hazırlanıyordu ve bittiğinde ekranın hâlâ kendisine ait olup olmadığına bakmıyordu.
**Nasıl yakalandı:** Gerçek dosyalar İngilizce sürümde art arda, beklemeden açılınca.
**Düzeltme:** Örnek, kullanıcı dosya açtıysa sonucunu yazmaz (sirdas #56).
**Kural:** Geç biten iş, sonucu yazmadan önce hâlâ geçerli mi diye bakar.
**Koruma:** `sirdas/test/tarayici/duman_test.py` → "açılışta hemen dosya açınca", her PR'da.
**Türdeş:** Otopano, Kıyas ve Sorgu Haritası'nda gerçek dosyalar sayfa açıldıktan hemen sonra yüklendi, hata görülmedi; yarış onlarda ayrıca sınanmadı.
**Anahtar:** yarış, açılış, örnek veri, eşzamansız
