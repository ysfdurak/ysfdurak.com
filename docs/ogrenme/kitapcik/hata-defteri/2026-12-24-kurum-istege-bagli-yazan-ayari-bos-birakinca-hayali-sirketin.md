<!-- bolum: Ürün ve iş mantığı -->
### Kurum, "isteğe bağlı" yazan ayarı boş bırakınca hayali şirketin ekipman ve kişileriyle açılıyordu
**Etiket:** proje=nabiz · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** nabiz · `kurulum/KURULUM.md`, `server/ana-veri.js`, `server/index.js` (24 Aralık 2026)
**Ne oldu:** Arıza Defteri adresi olmadan kurulan Nabız 18 hayali ekipman, 23 hayali kişi gösterdi; hayali yöneticiye PIN üretilebildi. Kendi listesini girecek yer yoktu.
**Kök neden:** "Nabız hiçbir durumda kapalı kalmasın" diye konan gömülü kopya demo içindi, kurum kipinde de devredeydi. Kılavuz da bağımlılığı isteğe bağlı sanıyordu.
**Nasıl yakalandı:** 24 Aralık 2026 denetimi: kurum kipi yalnız zorunlu ayarlarla açıldı.
**Düzeltme:** Kurumda adres yoksa sunucu nedenini yazıp durur; adres var ama Arıza Defteri henüz açılmadıysa listeler boş kalır ve yarım dakikada bir denenir.
**Kural:** Demo verisine düşen her yedek yol kurum kipinde kapalıdır. "İsteğe bağlı" yazan ayar boş bırakılarak kurulum bir kez denenir.
**Koruma:** nabiz `tests/yeniden-ac.test.js`
**Türdeş:** nabiz `server/pin.js` (aynı düzeltme). Kılavuzu üreten `araclar/kurulum/sunucu_kit_uret.py` (ysfdurak.com) hâlâ "isteğe bağlı" yazıyor: rapora yazıldı.
**Anahtar:** kurum kipi, gömülü veri, isteğe bağlı ayar, hayali ekipman
