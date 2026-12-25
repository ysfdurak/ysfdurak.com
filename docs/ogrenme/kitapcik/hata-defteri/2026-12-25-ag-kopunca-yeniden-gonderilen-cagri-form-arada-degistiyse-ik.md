<!-- bolum: Ürün ve iş mantığı -->
### Ağ kopunca yeniden gönderilen çağrı, form arada değiştiyse ikinci kez açılıyordu (tekrar)
**Etiket:** proje=emanet · tarih=2026-12-25 · ciddiyet=yuksek · bulan=ci-test · uygulanir=vps, worker
**Nerede:** `web/app.js` (gönderim kimliği); `tests/test_ekran_yarisi.py`
**Ne oldu:** EM-05 düzeltmesine rağmen yanıtı kaybolan çağrı yeniden gönderilince bazen ikinci çağrı açılıyordu. emanet#101'in kırmızı CI'ı bir gün boyunca zaman aşımı sanılıp açık kaldı.
**Kök neden:** Gönderim kimliği formun bütün içeriğinden türetiliyordu. İki basış arasında geç dönen cihaz yanıtı formu değiştirince içerik "yeni" sayılıyor, yeni kimlikle ikinci çağrı açılıyordu.
**Nasıl yakalandı:** Test işlemci yükü altında 8 kez koşturulunca 3'ünde tekrarladı; kırıldığı anda ekranın ve iki isteğin içeriği yazdırıldı.
**Düzeltme:** emanet#107 (1.3.1): kimlik sorunun metnine bağlı; form değiştiyse ekran eklenmeyen alanları söyler.
**Kural:** Tekrar gönderim kimliği kişinin niyetine bağlanır, ekranın kendiliğinden değiştirebildiği alanlara değil. Arada bir kırılan test yeniden koşturulup geçilmez: yük altında tekrarlanır ve kırıldığı andaki ekran okunur.
**Koruma:** emanet `tests/test_ekran_yarisi.py::test_ag_koparsa_ayni_cagri_iki_kez_acilmaz` (`gec_gelen_bilgi`): form iki basış arasında bilerek değiştirilir, sonuç makine hızına bağlı değil.
**Türdeş:** Öteki projelerin gönderim kimlikleri bu kayıtta denetlenmedi.
**Anahtar:** çift kayıt, istemci_id, idempotent, ağ kopması, yarış, emanet
