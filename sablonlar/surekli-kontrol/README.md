# Sürekli kontrol: çalışıyor ama sonucu yanlış olan gerilemeyi PR'da yakalar

Aynı **altın sorular** iki koda sorulur: PR'ın kodu ve ana daldaki kod. Doğru cevap uygulamadan bağımsız hesaplanır. Doğru yapılan bir soru
yanlışa dönerse iş akışı kırmızıdır. Birim testi yazanın aklına gelen durumu dener; bu düzenek yüzlerce girdide sonucun kendisine bakar.

**Nereden geldi (27 Aralık 2026):** ilk kez Video Zaman Etüdü'nde kuruldu (PR 84). Bağımsız ölçümde geçmişte yaşanmış 19 hatanın 19'u kırmızı,
21 zararsız değişikliğin 21'i yeşil çıktı. Yarış PR'a yaklaşık 15 saniye ekliyor. Kurulurken uygulamada bilinmeyen üç hata bulundu.

## Dosyalar

| Dosya | Ne | Projede |
|---|---|---|
| `yaris.mjs` | Koşturma, karşılaştırma, karar, özet | Kopyalanır, elle değişmez (`tara.py` → `kopya-sapma`) |
| `yaris_isci.py` | Python uyarlayıcısını koşturur | Yalnız Python projesinde, elle değişmez |
| `surekli-kontrol.yml` | İş akışı: PR, elle, pazar 03:47 | Bir kez kurulur, kurulum adımı projeye göre düzenlenir |
| `esitle.sh` | Kopyalar | - |
| `yaris.test.mjs` | Bu klasörün testi (`site-kontrolu.yml` koşar) | - |

```bash
bash sablonlar/surekli-kontrol/esitle.sh ../proje tests/altin            # uyarlayici.mjs
bash sablonlar/surekli-kontrol/esitle.sh ../proje tests/altin --python   # uyarlayici.py
```

## Yeni projede yazılacaklar

Hepsi soru klasöründe durur (`ALTIN`, ör. `tests/altin`). Çalışan örnek: `video-zaman-etudu/Web/tests/altin`.

1. **`hesap.py`: bağımsız hesap.** Uygulamanın kodunu içe aktarmaz, çıktısını okumaz. Üretecin bildiği gerçeği kullanır (iş kaç kez yapıldı),
   aynı şeyi girdiden tahmin etmez. Yöntem `BENI-OKU.md`'de yazar; uygulamayla ortak kullanılan tablo ve sınırların kaynağı da. Kaynağına
   bakılmadıysa "doğrulanmadı" yazılır.
2. **`uret.py`: üreteç.** `altin.json`'u yazar. Üç kullanımı olmalı: seçeneksiz (depodaki dosya), `--denetle` (dosya üreteçle aynı mı; değilse
   çıkış 1), `--tohum N --cikti dosya` (taze sorular). Her kümenin kendi rastgele dizisi olur: `random.Random(f"zor-{tohum}")`.
3. **`uyarlayici.mjs` ya da `uyarlayici.py`:** bir soruyu uygulamaya sorar (aşağıda).
4. **`bilinen.json`:** `{"acik": [], "kabul": [], "eskiKayit": []}`.
5. **`eski-kayit/*.json`:** uygulamanın kaydettiği dosya varsa. Yayımlanmış sürümlerin **koduyla** üretilir (`git worktree add … v1.2.0`), Release
   indirilmez. Öğe: `{"id": "v1.2.0/konu", "beklenen": {o gün gösterilen sayılar}, …uyarlayıcının açacağı kayıt}`.
6. **`BENI-OKU.md`:** yöntem ve kırmızı olunca ne yapılacağı.

**Kümeler:** `gundelik` (en az 120, sahada her gün olan), `zor` (en az 80), `bozuk` (en az 20), `defterden` (hata defterindeki her sonuç hatasına en az
bir soru, kimliğiyle). `gundelik` adı sabittir: o kümede gerileme gerekçeyle geçilemez.

**Önce iki envanter (`BENI-OKU.md`):** *kural envanteri*, çekirdeğin her kuralı ve dalı için onu tetikleyen soru ile yanından geçen komşu soru; *çıktı envanteri*,
kullanıcının gördüğü her alan, MCP ve komut satırının her parametresi. Sonunda *mutasyon taraması*: çekirdeğin koşulları tek tek bozulur, yakalanmayan her
anlamlı bozma için soru yazılır, oran belgeye yazılır. Üreteç dünyayı uygulama gibi görmesin: sütun adı kaynaktakinden, düzey adı sütundan farklı da olmalı.

**Hakem çıktının yazılışına değil anlamına bakar:** betik ve kod çıktısı ayrıştırılıp karşılaştırılır; boşluk, satır bölme, sıra ve yorum fark sayılmaz.

**Kaçmasın diye:** her sınırın altı, üstü ve tam kendisi ayrı sorudur. Dışa aktarılan dosyanın her sütunu iki dilde okunur. Kaydedip açınca aynı
sayılar yeniden sorulur.

## altin.json

```json
{"tohum": 20261227, "tolerans": {"goreli": 1e-7, "mutlak": {"gereken": 1}},
 "adlar": {"genel": "", "toplam": "çevrim başına süre (sn)", "ekran": "Ekran"},
 "sorular": [{"id": "zor-012", "kume": "zor", "konu": "yarım kalan çevrim", "girdi": {}, "beklenen": {"genel": {"toplam": 10}}}]}
```

- `beklenen` iç içe olabilir: sayı, metin, doğru/yanlış, `null` ya da liste. Program reddetmeliyse `{"hata": "red"}`.
- `mutlak`: alanın son adına göre pay. `adlar`: özetteki sözcükler; boş olan yazılmaz.
- `agir` (dosyanın başında, `tolerans` gibi): en ağır yanlışların alan adları, ör. `["yanlisAday"]`. Bu alanda gerileme hiçbir kümede gerekçeyle
  geçilemez; iki sürüm de yanlışsa ancak `bilinen.json` → `acik`'ta yazıyorsa yeşil kalır. Listenin değişmesi özette büyük yazılır.
- `bilinemez: "neden"`: doğru sayı girdiden çıkmıyor, uygulama yaklaşık değer verip uyarıyor. Özete yalnız sayısı yazılır; uyarı kaybolursa kırmızı.

## Uyarlayıcı

| İşlev | Döner |
|---|---|
| `yukle(kök)` | O klasördeki uygulama. Kök PR'da `.`, ana dal için `.yayinda`. İki sürüm ayrı süreçte koşar |
| `kostur(sürüm, soru)` | `{ gorunum: { ekran: {…}, "Excel EN": {…} }, uyari }` ya da `{ hata }` |
| `eskiKayit(sürüm, kayıt)`, Python'da `eski_kayit` | Aynı biçim. Yalnız `eski-kayit` varsa gerekir |

- `gorunum`: aynı sonucun kullanıcıya göründüğü her yer (ekran, kaydedip açınca, Excel, CSV). Alan adları `beklenen` ile aynıdır. Bir görünüm
  beklenenin bir bölümünü verebilir; her alan en az birinde bulunmalıdır.
- `uyari`: uygulama sonucun kesin olmadığını **bu soruda** söyledi mi? `true`, `false` ya da görünüm başına `{ekran: true}`. Hep `true` yazılmaz:
  sessiz yanlış görünmez olur.
- `hata`: uygulamanın kendi, nedeni yazılı reddi `"red"`; başka her hata `"çöktü: …"`.
- Ana dalda henüz olmayan işlev koşullu çağrılır (`core.yeni?.()`), yoksa eski sürüm bütün soruyu koşamaz. Sütunlar başlık adıyla okunur.
- Zaman, rastgelelik ve ağ kullanılmaz: iki koşu aynı sonucu vermelidir.

### Python projesi

```python
import importlib, sys

def yukle(kok):
    sys.path.insert(0, kok)                      # paket src/ altındaysa f"{kok}/src"
    return importlib.import_module("paketim.hesap")

def kostur(surum, soru):
    try:
        return {"gorunum": {"ekran": {"toplam": surum.topla(soru["girdi"])}}, "uyari": False}
    except surum.GirdiHatasi:
        return {"hata": "red"}
    except Exception as e:                       # beklenmeyen hata doğru sayılmaz
        return {"hata": f"çöktü: {e}"}
```

Paket `pip install -e .` ile kuruluysa ana daldaki kod yerine PR'ınki yüklenebilir. `yukle` içinde denetleyin:
`assert surum.__file__.startswith(os.path.abspath(kok))`. Yarış Node ister (`ubuntu-latest`'te var, iş akışı da kurar); başka Python için `PYTHON` değişkeni.
Başka dildeki uygulamayı `uyarlayici.mjs` alt süreçle çağırabilir.

## Ne zaman kırmızı

- `gundelik` kümesinde ana dal doğru, PR yanlış.
- Öteki kümede aynı durum, `bilinen.json` → `kabul`'de gerekçesi yoksa.
- `agir` alanlardan biri yanlış: hangi küme olursa olsun.
- Uyarısız yeni yanlış. Taze sorularda (`--sessiz-kirmizi 1`) listede olmayan her uyarısız yanlış.
- Eski kayıt bugün başka sonuç veriyor, uygulama söylemiyor ve gerekçesi yazılı değil.
- Eski kayıt sayısı ya da karşılaştırılan alan sayısı ana dala göre azaldı.
- Sürümlerden biri koşamadı.

- Bir sorunun beklenen değeri boş ya da ortak soruların beklenen alanları azaldı (`bilinen.json` → `alan`: `{"ad": "katki", "neden": "…"}` yazılmadıysa).
- **Hakem yumuşadı:** soru klasöründeki bir kod dosyası değişince ana daldaki düzenek de yeni kodu yargılar. Onun yanlış dediğine PR'daki hakem demiyorsa kırmızı.
  Hakemin kendisi hatalıysa `bilinen.json` → `hakem`: `{"ad": "silinmeyen", "neden": "liste alt alta yazılınca okunamıyordu"}`; birleşince satır silinir.

İki sürümün de yanlış yaptığı soru kırmızı değildir, "bilinen açık" diye listelenir. Düzelince listeden düşülmesi istenir.

**Kontrolü gevşeten değişiklik gizlenmez.** Özetin ilk satırı ana dala göre değişenleri büyük yazar: silinen, girdisi, beklenen değeri ya da kümesi değişen
soru; yeni gerekçe; karşılaştırma payı; soru klasöründe değişen, eklenen ya da silinen her kod dosyası (hesap, üreteç, hakem, uyarlayıcı, yarış) ve eski kayıt; eski kayıt ve alan sayısı. Projeye ilk kurulduğu PR'da ana dalda
soru dosyası olmadığı için karşılaştırma yapılamaz ve özet bunu söyler.

## Kurulum bitti denmeden

1. Hata defterinden seçilen en az 12 gerçek hata tek tek geri konur; en az 11'i kırmızı olmalı. Hataları soruları yazmayan biri seçer; kuranın kendi listesi kanıt değildir.
2. En az 10 zararsız değişiklik (ad, yorum, sıra, metin) yeşil kalmalı.
3. Beklenenlerin 30'u üçüncü bir yolla denetlenir; yanlış beklenen 0 olmalı.
4. İki koşu aynı sonucu vermeli, PR'a eklenen süre 3 dakikayı geçmemeli.

GitHub kırmızı yarışla birleştirmeyi ancak "Yayındaki sürümle yarış" ana dalda zorunlu denetim yapılırsa engeller. Bu depo ayarıdır, kullanıcının kararıdır.
