<!-- bolum: Ürün ve iş mantığı -->
### Depo doluyken yedek "geri yüklendi" deyip kaydetmiyordu (tekrar)
**Etiket:** proje=kesit-excel · tarih=2026-12-23 · ciddiyet=yuksek · bulan=claude · uygulanir=statik
**Nerede:** `docs/js/durum.js`, Kesit Power BI `app/app.js`, Kesit İstatistik `docs/v10-alistirma.js`
**Ne oldu:** Depo doluyken 8 derslik yedek "geri yüklendi" göründü, yenileyince 0'dı. İstatistik'te çözülen görev uyarısız kayboldu.
**Kök neden:** Ortak uyarı 19 Aralık'ta yalnız ana kayıt yoluna konmuştu; yedek ve ders görevleri başka yoldan yazıyordu.
**Nasıl yakalandı:** Portföy denetiminde depo doldurulup beş Kesit denendi; SQL ve Python doğru uyardı.
**Düzeltme:** Bütün kayıt yolları sonucu döndürür ve aynı uyarıyı gösterir (kesit-excel PR #40, kesit-istatistik PR #44, kesit-powerbi PR #95 ve #96).
**Kural:** Aynı veriye yazan her yol tek kaydetme işlevinden geçer.
**Koruma:** Üç deponun tarayıcı ön testi depoyu doldurur, her PR'da.
**Türdeş:** Kesit SQL ve Python ekranda denendi, doğru.
**Anahtar:** localStorage, yedek, geri yükle, ilerleme
