<!-- bolum: Güvenlik ve gizlilik -->
### Gizlenen değer başka sütunda da geçince o sütun yarı gizli kaldı, söylenmedi
**Etiket:** proje=sirdas · tarih=2026-12-23 · ciddiyet=orta · bulan=kullanici · uygulanir=statik
**Nerede:** Sırdaş 1.3.7, web, Excel eklentisi ve MCP (23 Aralık 2026)
**Ne oldu:** Yalnız Mahalle gizlenince, adı mahalle olarak da geçen ilçeler İlçe sütununda `[MAHALLE_219]` oldu, BUCA ve KONAK açık kaldı. Açık ilçeler gizlileri elemeyle tahmin ettirir; yapay zekâ ilçeyi mahalle sanabilir.
**Kök neden:** Değer yayma tek tek hücrelere bakıyordu; seçilmemiş sütunun bütünü tutarlı mı diye bakan denetim yoktu.
**Nasıl yakalandı:** Kullanıcı, gerçek askıda fatura verisiyle Excel denemesinin çıktısını açıp "bilinçli mi" diye sordu.
**Düzeltme:** Yarı gizli sütun bildirilir; web'de ve eklentide tamamı gizlenir ya da tamamı açık bırakılır (sirdas #59).
**Kural:** Kendiliğinden yapılan değişiklik seçilmemiş bir alanı kısmen etkiliyorsa bu söylenir ve karar kullanıcıya bırakılır.
**Koruma:** `sirdas/test/yari-gizli.test.js`, `sirdas/test/eklenti/iki_bolme_test.py` ve `sirdas/test/tarayici/duman_test.py`, her PR'da.
**Türdeş:** yok: maskeleme yalnız Sırdaş'ta; web, eklenti ve MCP aynı çekirdeği kullanır, üçü birlikte düzeltildi.
**Anahtar:** Sırdaş, maskeleme, etiket, yayma, sütun, ilçe, mahalle, Excel eklentisi
