# Projeler kitabına yeni proje ekleme

Projeler kitabı (Ünite Atölyesi → Projeler) ilk iki ünitede ortak konuları, sonra her projeyi bir ünite olarak gösterir. Yeni proje en alta eklenir. Sıradakiler: WDL (Warehouse Decision Lab) ve Sorter Studio, depoları açılıp revizyonları bitince.

## 1. Proje deposunda soru bankası

`docs/ogrenme/sorular.json` (biçim için örnek: `ysfdurak/emanet` ya da `ysfdurak/ivme-oneri-kaizen`):

```json
{
  "surum": 1, "proje": "<depo adı>", "ad": "<Proje adı>",
  "uniteler": [{ "id": "u1", "ad": "Ne çözüyor" }],
  "sorular": [{
    "id": "x-001", "unite": "u1", "tur": "yaz",
    "soru": "…", "cevap": "…",
    "anahtar": ["nokta 1", "nokta 2|eş anlamlısı"],
    "ipuclari": ["…", "…", "…"],
    "kaynak": [{ "dosya": "docs/PROJE_REHBERI.md", "alinti": "dosyada aynen geçen kısa metin" }]
  }]
}
```

- `tur`: `yaz` (kendi cümlenle), `senaryo` (şu oldu, ne yaparsın), `bozarak` (şunu bozarsan ne olur), `mulakatci` (mülakat sorusu), `bosluk` (şıklı boşluk; `secenekler` ister).
- Üç ipucu, en az bir anahtar nokta, en az bir kaynak zorunlu.
- Kapsam önerisi: ne çözüyor, mimari, veri, ana algoritmalar, güvenlik, kurulum, testler, sınırlar, mülakat soruları. Proje başına 40–70 soru.
- Senaryo ve mülakatçı soruları "Arıza ve senaryo" ile "1 dakikada anlat"ı besler; her türden en az 5 olsun.

## 2. Kaynak denetimi CI'da

```sh
cp ../ysfdurak.com/tools/ogrenme-kontrol.mjs tools/
```

Test iş akışına bir adım: `node tools/ogrenme-kontrol.mjs`. Belge ya da kod değişip alıntı koparsa CI kırmızıya döner.

## 3. Proje dosyası (genel bakış)

ysfdurak.com `docs/ogrenme/kitapcik/projeler/<ad>.md`. Örnek: `projeler/emanet.md`. Bölümler:

- **Ürün:** hangi sorunu çözüyor, kimin için ve akış, rakiplerden farkı, senin koyduğun kurallar.
- **Çalışma mantığı:** ana algoritmalar ve kurallar, neden böyle.
- **Mimari ve teknoloji:** her seçim için `**Alternatifler:**` (ne vardı, neden seçilmedi): çatı, barındırma, veritabanı.
- **Ürün kararları:** veri gizliliği, yapay zekâ kullanıp kullanmama, kullanıcı hesabı (yoksa eklenseydi ne olurdu), bildirim, mobil/PWA.
- **Kalite:** yük testi sonuçları, testler, sınırlar ve sonraki adımlar.

**Görseller (zorunlu):** İlk bölüm `## Bir bakışta`: açılış ekranının görüntüsü ve 3-4 sayı kartı. Her ana konuda, anlatılan ekranın görüntüsü:

```
**Ekran:** <proje>/risk-haritasi.webp | Ne görüldüğünü anlatan bir cümle
**Akış:** Adım 1 → Adım 2 → Adım 3          (çalışma mantığı; özette ve infografikte akış şeması olur)
**Sayılar:** Etiket = değer (ayrıntı); Etiket = değer   (sayı kartları)
```

Ekran görüntüleri `docs/ogrenme/gorsel/<proje>/` altında WebP (genişlik en çok 1280 px; telefon için 390 px görünümünden). Kaynak: sitedeki `public/img/<proje>/`, projenin `docs/ekranlar/`'ı ya da uygulamayı yerelde çalıştırıp Playwright'la çekmek (örnek: Emanet `python -m emanet`, sonra her `#ekran` adresinin görüntüsü). Görseli olmayan proje dosyası kabul edilmez: dosya yoksa ayrıştırıcı durur.

`tools/ogrenme-kitapcik.py` → `GRUPLAR`'a `"kitapcik-proje-<ad>.json": ("<Ad> proje dosyası", "p<harf>", ["projeler/<ad>"])` satırı; `tools/ogrenme-kitap.py` → `BANKALAR` satırının listesine bu dosya ilk sırada.

## 4. Dosya ve görev eşleştirmeleri

ysfdurak.com `docs/ogrenme/ciftler.json`'a projenin ana dosyaları (8–12 tane): `proje` (ünite adıyla aynı), `sol` (dosya), `sag` (ne yaptığı, tek satır), `kaynak` (projenin dosya tablosundan aynen alıntı).

## 5. Kitaba ekle

`tools/ogrenme-kitap.py` → `BANKALAR` listesinin **en altına** bir satır:

```python
("WDL", "<depo adı>", [H / "<depo adı>/docs/ogrenme/sorular.json"]),
```

Sonra:

```sh
OGRENME_DEPOLAR=.. node tools/ogrenme-kontrol.mjs
python3 tools/ogrenme-kitap.py .. <çıktı klasörü>
```

Üretilen `projeler.json` Ünite Atölyesi'nin `kitaplar/` klasörüne yayımlanır (Claude yapar). Haftalık güncellik radarı da depolardaki soru bankalarını ve kitapçıkları kontrol edip kitabı yeniler.
