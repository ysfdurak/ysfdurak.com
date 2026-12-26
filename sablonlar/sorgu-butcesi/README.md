# Sorgu bütçesi: performans gerilemesini PR'da yakalayan test

Sık çağrılan her ucun SQL sayısını **iki veri büyüklüğünde** sayar. Sayı veriyle büyürse (satır başına sorgu, N+1) ya da projenin
bütçe dosyasındaki sınırı aşarsa test kırmızıdır; ileti en çok yinelenen sorguyu söyler.

**Neden (25 Aralık 2026):** Zimmet'te belge iptali (#75) kişi × belge türü başına sorgu ekledi. PR testleri geçti; gece ortak yük
testinde 1000 kullanıcıda p95 11 → 433 ms ve 521 bağlantı hatası çıktı (zimmet #81, hata defteri). Gece testi gürültülüdür
(koşucu farkı, komşular) ve birleştikten sonra koşar. Sorgu sayısı gürültüsüzdür ve PR'da sayılabilir. Şablon ilk turda
Kalkan'da (pano 165 → 781 sorgu, kurumda gelen kutusu 600 meta sorgusu), Destek Merkezi'nde (okuma 120 → 1643), Nabız'da
(ekipman listesi ekipman başına iki sorgu) ve Emanet'te (tekrarlayan cihaz başına sorgu) gerçek bulgu çıkardı.

## Dosyalar

| Dosya | Ne |
|---|---|
| `sorgu-butcesi.mjs` | Node: sayaç (`sorguSayaci`), sürücü bağlayıcıları, `butceDenetle`, `butceOku` |
| `sorgu_butcesi.py` | Python eşi: `SorguSayaci` (sqlite3, SQLAlchemy), `butce_denetle`, `butce_oku` |
| `sorgu-butcesi.test.mjs`, `test_sorgu_butcesi.py` | Şablonun birim testleri (site-kontrolu.yml koşar) |
| `esitle.sh` | Projeye kopyalar: `bash sablonlar/sorgu-butcesi/esitle.sh ../kalkan tests/sorgu-butcesi.mjs` (`.py` hedefte Python eşi) |

Kopya elle değişmez (dosya başındaki `Kaynak:` satırı; `tara.py` → `kopya-sapma`). Hata önce şablonda düzeltilir, `SURUM` artar,
sonra `esitle.sh` ile yayılır. Aynı depodaki servis (ysfdurak.com `sunucu/olcum`) kopyalamaz, doğrudan içe aktarır.

## Sayaç

Süreçteki her deyim çalıştırması sayılır; `BEGIN/COMMIT/ROLLBACK/SAVEPOINT/RELEASE` sayılmaz.

| Veri katmanı | Node | Python |
|---|---|---|
| `node:sqlite` (DatabaseSync) | `await nodeSqliteSay(sayac)`: `StatementSync` all/get/run/iterate ve `exec` | – |
| better-sqlite3 | `betterSqlite3Say(sayac, Database)` | – |
| node-postgres (`pg`) | `pgSay(sayac, pg)`: `Client.prototype.query` (Pool da buradan geçer) | – |
| Depo nesnesi (`store.all/get/run`, `db.query`) | `sayac.sar(nesne, ['all', 'get', 'run'])`: sayan kopya (PGlite, D1 taklidi) | – |
| sqlite3 | – | `with sayac.sqlite_connect_yamasi():` (blokta açılan her bağlantı) ya da `sayac.sqlite_bagla(con)` |
| SQLAlchemy | – | `sayac.sqlalchemy_bagla(engine)` |

`sayac.kaldir()` yamaları geri alır. Python'da `sqlite3` izi bağlanmış değeri metne açar; ileti için sayı ve metin değerleri `?` olur.

## Bütçe dosyası ve kurallar

`tests/sorgu-butcesi.json` (proje):

```json
{ "_aciklama": "…", "uclar": { "GET /api/pano": 29, "GET /api/riskler": { "en_cok": 14, "pay": 2, "neden": "…" } } }
```

`butceDenetle({ sayac, kur, uclar, butce })` her ucu küçük ve büyük veride **bir kez, soğuk** çağırır ve şunlarda hata döner:

- büyük veride sayı küçüktekinden fazla (`pay` kadar fark serbest, `neden` zorunlu): satır başına sorgu;
- küçük veride sayı bütçeden fazla;
- ölçülen uç bütçede yok, bütçedeki uç ölçülmüyor (sessiz düşme yok);
- bütçe ölçülenin çok üstünde (gevşek: `n + max(3, n/2)`): düzeltme sayıyı düşürünce bütçe de düşer, yeni N+1 boşlukta kaybolmaz.

`SORGU_BUTCESI_YAZ=1` ölçülen sayıları bütçe biçiminde yazdırır (ilk kurulum: ölçülen + ~%20). Bütçeyi yükseltmeden önce satır
başına sorgu olmadığını doğrula.

## Projeye kurulum

1. `esitle.sh` ile kopyala; testi projenin test klasörüne `sorgu-butcesi.test.*` (Node), `test_sorgu_butcesi.py` (Python) ya da
   `sorgu-butcesi.integration.cjs` adıyla yaz. Kapsam denetimi (`araclar/portfoy/kapsam.py`) bu adlara bakar.
2. **Uçlar:** yük senaryosunun (`tests/yuk/senaryo.py`, k6 betiği) ekranlarının çağırdığı uçlar; mümkünse HTTP üzerinden (oturum,
   alan açma, rol çerezi de sayılır), rolüyle. Her istek başarılı yanıt almalı (bozuk istek sıfır sorguyla "geçmesin").
3. **İki büyüklük:** aynı şekilde, aynı dönemde daha çok satır. Projenin kendi üreticisiyle küçük veri; büyük veri için kayıtları
   kimlikleri ve aralarındaki bağlar tutarlı kopyalanarak 5 katı (Kalkan, Arıza Defteri), üretici çarpanı (Nabız, Emanet, Pusula)
   ya da iki üretici ayarı (Destek). Listelerin büyüdüğü her boyut: satır, kişi, ekipman, cihaz.
4. **Gürültü kaynakları:** arka plan işi (zamanlayıcı, arkada model eğitimi) ölçüme sorgu katar; testte kapat ya da istek içine al
   (Emanet: `ISTEK_ICI_SN`). Önbellek iki ortamı karıştırmasın: farklı tohum ya da ayrı veritabanı dosyası.
5. **Düzeltirken:** toplu sorgu, satır başına sorgunun kullandığı dizinle ve aynı sırada okumalı (ör. `CROSS JOIN` ile dış döngüyü
   sabitlemek, `INDEXED BY`); yanıtların öncesi ve sonrası aynı olduğunu iki büyüklükte karşılaştır. Projenin sorgu planı testi
   (Kalkan `tests/buyuk-veri.test.js`) varsa yeşil kalmalı.

## Kullanım

```js
import { sorguSayaci, nodeSqliteSay, butceDenetle, butceOku } from './sorgu-butcesi.mjs';
test('uçların sorgu sayısı veriyle büyümez', async (t) => {
  const sayac = sorguSayaci();
  await nodeSqliteSay(sayac);
  t.after(() => sayac.kaldir());
  const { hatalar } = await butceDenetle({ sayac, kur: (buyuk) => sunucuAc(buyuk), uclar: { 'GET /api/pano': (o) => o.iste('/api/pano') },
    butce: butceOku(new URL('./sorgu-butcesi.json', import.meta.url)) });
  assert.deepEqual(hatalar, []);
});
```

```python
sayac = SorguSayaci()
with sayac.sqlite_connect_yamasi():
    sonuc = butce_denetle(sayac, kur, {"GET /api/ozet": lambda o: o.iste("/api/ozet")}, butce_oku("tests/sorgu-butcesi.json"))
assert sonuc["hatalar"] == []
```

Örnekler: kalkan, nabiz, ariza-defteri, diyalog-atolyesi, pusula-is-takip `tests/(server/)sorgu-butcesi.test.js`, destek-merkezi
`tests/sorgu-butcesi.test.mjs`, emanet `tests/test_sorgu_butcesi.py`, ivme-oneri-kaizen `tests/sorgu-butcesi.integration.cjs`,
ysfdurak.com `sunucu/olcum/test/sorgu-butcesi.test.js`, zimmet `tests/sorgu-butcesi.test.js` (ilk biçim, bütçe testin içinde).

**Kapsam:** `python3 araclar/portfoy/kapsam.py --depolar <klonlar>` "Sorgu bütçesi testi olmayan sunucu projesi" satırını yazar
(haftalık tarama). SQL'i olmayan sunucu envanterde `"muaf": {"sorgu-butcesi": {"gerekce": "…"}}` ile çıkar (Termin, Nabız Analiz).
