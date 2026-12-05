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

## 3. Dosya ve görev eşleştirmeleri

ysfdurak.com `docs/ogrenme/ciftler.json`'a projenin ana dosyaları (8–12 tane): `proje` (ünite adıyla aynı), `sol` (dosya), `sag` (ne yaptığı, tek satır), `kaynak` (projenin dosya tablosundan aynen alıntı).

## 4. Kitaba ekle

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
