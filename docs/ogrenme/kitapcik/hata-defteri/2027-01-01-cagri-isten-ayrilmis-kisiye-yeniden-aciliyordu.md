<!-- bolum: Ürün ve iş mantığı -->
### Çağrı işten ayrılmış kişiye yeniden açılıyordu
**Etiket:** proje=emanet · tarih=2027-01-01 · ciddiyet=orta · bulan=hoyrat-test · uygulanir=vps,worker
**Nerede:** emanet/otomasyon.py `teyit`
**Ne oldu:** Açan "devam ediyor" deyince çağrı ayrılan kişiye döndü.
**Kök neden:** Yeniden açma atananın hâlâ çalıştığına bakmıyordu; ayrılışta yapılan yönlendirme yalnız açık çağrılara uygulanıyordu.
**Nasıl yakalandı:** İleri hoyrat turu (31 Aralık 2026); testi yapmayan ikinci ajan yeniden üretti.
**Düzeltme:** emanet#122: atanan ayrılmışsa `yeniden_ata`.
**Kural:** Kapalı kaydı yeniden açan yol, bağlı kişinin hâlâ etkin olduğunu denetler.
**Koruma:** `emanet/tests/test_kalan_ocak.py`, `emanet/tests/bozma.json` S05
**Türdeş:** yok: çağrıyı "devam ediyor" cevabıyla eski sorumlusuna geri açan akış yalnız Emanet'te
**Anahtar:** ayrılan kişi, yeniden açma, teyit
