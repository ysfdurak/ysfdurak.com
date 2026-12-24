<!-- bolum: Ürün ve iş mantığı -->
### Ağ kopunca aynı çağrı iki kez açılıyordu
**Etiket:** proje=emanet · tarih=2026-12-24 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** emanet · `emanet/api.py` cagri_ac, `web/app.js` çağrı formu (24 Aralık 2026)
**Ne oldu:** Sunucu çağrıyı açtı ama yanıt telefona ulaşmadı; kullanıcı yeniden gönderince ikinci çağrı açıldı. Ayrıca bağlantı hatasından sonra düğme kapalı kalıyordu.
**Kök neden:** İstek kimlik taşımıyordu, sunucu tekrarı yeni çağrıdan ayıramıyordu. Düğmeyi açan satır yalnız başarı yolundaydı.
**Nasıl yakalandı:** 24 Aralık 2026 denetimi; düğme hatası, yanıtı bilerek kesen tarayıcı testinde çıktı.
**Düzeltme:** Ekran gönderim başına kimlik yollar; aynı hesaptan aynı kimlik gelirse ilk çağrı döner ve ekran bunu söyler. Hata olunca düğme yeniden açılır.
**Kural:** Kayıt açan her istek gönderim kimliği taşır; kimlik hesaba bağlanır, tekil dizinle korunur.
**Koruma:** emanet `tests/test_denetim_24.py`, `tests/test_ekran_yarisi.py`
**Türdeş:** Zaten korunuyor: ariza-defteri (API Idempotency-Key), nabiz (kontrol istemciId), kalkan (bildirim istemciId). zimmet teslim ucu ayrıca denenmedi. emanet MCP `cagri_ac` aracında kimlik yok.
**Anahtar:** çift kayıt, yeniden deneme, idempotency, ağ kopması, istemci_id
