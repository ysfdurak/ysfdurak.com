<!-- bolum: Ürün ve iş mantığı -->
### Belgede var denilen Power BI bağı gerçek dosyada kurulmuyordu
**Etiket:** proje=sorgu-haritasi · tarih=2026-12-31 · ciddiyet=orta · bulan=claude · uygulanir=sorgu-haritasi
**Nerede:** sorgu-haritasi `web/js/embedded.js`, `web/js/project.js`; README "Power BI anlam katmanı".
**Ne oldu:** README "zincir SQL sütunundan Power BI sütununa kadar izlenir" diyordu. 26 gerçek PBIP modelinin yalnız birinde bağ kuruluyordu; Wide World Importers'ta 22 sütunun hiçbiri bağlı değildi. Ekran bunu söylemiyordu, liste sessizce boştu.
**Kök neden:** Power Query'nin yalnız kaynak satırı okunuyordu; yeniden adlandırma, başka sorguya başvuru, DirectLake bölümü ve eski .pbix'in DataMashup'ı yok sayılıyordu. Testlerdeki örnek modeli biz yazmıştık ve hepsinde sütun adı veritabanındakiyle aynıydı.
**Nasıl yakalandı:** Tek zincir özelliği yazılmadan önce var olan bağ gerçek bir depoda (SQL, SSIS ve PBIX birlikte) koşuldu.
**Düzeltme:** `mquery.js` adımları izliyor; SSIS eşlemesi, yordam çıktısı ve geçici tablolar akışa girdi. İzlenemeyen sütun ekranda "izlenemedi" diye yazıyor.
**Kural:** Bir bağ kurma özelliği "var" diye yazılmadan önce bizim yazmadığımız dosyalarda kaç öğeyi bağladığı sayılır. Bağlanamayan öğe ekranda sayısıyla görünür; boş liste başarı gibi durmaz.
**Koruma:** sorgu-haritasi `tests/zincir.test.mjs` (cevabı bilinen zincirler, izlenemeyen sütun ayrı durum) ve `tests/ekran/zincir_testi.py` (CI'da).
**Türdeş:** measure-sieve: aynı metni yalnız "kullanılıyor mu" için okuyor, sütun bağı kurmuyor.
**Anahtar:** power query, soy ağacı, sütun kökeni, gerçek veri, sessiz boş liste
