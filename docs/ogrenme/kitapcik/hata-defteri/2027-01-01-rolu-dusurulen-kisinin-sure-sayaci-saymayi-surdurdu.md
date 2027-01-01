<!-- bolum: Ürün ve iş mantığı -->
### Rolü düşürülen kişinin süre sayacı saymayı sürdürdü
**Etiket:** proje=pusula-is-takip · tarih=2027-01-01 · ciddiyet=orta · bulan=hoyrat-test · uygulanir=vps,worker
**Nerede:** pusula-is-takip `src/shared/workspaceService.js` (member, timer_stop)
**Ne oldu:** Sayacı çalışan kişi görüntülemeye alınınca sayaç açık kaldı; durdurmak istediğinde 403 aldı.
**Kök neden:** Rol denetimi sayaç durdurmadan önce geliyordu; üye kaydı değişince süren işe bakılmıyordu.
**Nasıl yakalandı:** İleri hoyrat turu (31 Aralık 2026); testi yapmayan ikinci ajan yeniden üretti.
**Düzeltme:** pusula-is-takip#129: rol görüntülemeye düşünce ya da kişi kapatılınca açık sayacı kapanır; eskiden açık kalanı kendisi durdurabilir.
**Kural:** Yetkiyi azaltan işlem, kişinin süren işini (sayaç, kilit, açık oturum) aynı anda kapatır. Kişi kendi açtığını kapatabilir.
**Koruma:** `pusula-is-takip/tests/unit/kuralSinirlari.test.js`, `pusula-is-takip/tests/bozma.json` (rol-dususu-sayac).
**Türdeş:** yok: kişiye bağlı çalışan süre sayacı yalnız Pusula'da
**Anahtar:** sayaç, görüntüleme rolü, 403, timer_stop, üye kapatma
