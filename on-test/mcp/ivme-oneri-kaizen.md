# MCP turu (ön test 4c) · ivme-oneri-kaizen

Tarih: 19 Aralık 2026 · Ajan: A · Sürüm: main (2.2.0) · Taşıma: Streamable HTTP (`/api/mcp`, kişisel Bearer anahtar)
Yerel koşum: derlenmiş API rotaları + bellek içi SQLite (depo testlerinin yolu), `initialState` örnek verisi (12 öneri),
yönetici Tanımlar'dan MCP'yi açtı, 6 rol için anahtar üretildi; sunucu `127.0.0.1:18101/mcp`. Canlıya istek atılmadı.

## 1. Otomatik denetim (düzeltmeden önce)

```
## MCP turu: otomatik denetim

Araç: 5 (okuyan 5) · Talimat: var · K 0 · Y 0 · O 5 · D 5

- [D] bekleyen_islerim · dil-yok: Portföy kuralı: araçlar "dil" (tr/en) parametresi alır
- [D] oneri_detayi · dil-yok: Portföy kuralı: araçlar "dil" (tr/en) parametresi alır
- [D] benzer_oneriler · dil-yok: Portföy kuralı: araçlar "dil" (tr/en) parametresi alır
- [D] gecikenler · dil-yok: Portföy kuralı: araçlar "dil" (tr/en) parametresi alır
- [D] kazanc_ozeti · dil-yok: Portföy kuralı: araçlar "dil" (tr/en) parametresi alır
- [O] benzer_oneriler · parametre-aciklamasiz: "baslik" parametresinin açıklaması yok (1 araçta)
- [O] benzer_oneriler · parametre-aciklamasiz: "sorun" parametresinin açıklaması yok (1 araçta)
- [O] benzer_oneriler · parametre-aciklamasiz: "cozum" parametresinin açıklaması yok (1 araçta)
- [O] benzer_oneriler, kazanc_ozeti · parametre-aciklamasiz: "bolum" parametresinin açıklaması yok (2 araçta)
- [O] gecikenler · hata-yakalanmadi: Yanlış türde parametreyle çağrı hata olarak dönmedi (isError yok)

Varsayılan yanıt boyutları (karakter): bekleyen_islerim 489, benzer_oneriler 82, gecikenler 1095, kazanc_ozeti 791
```
Komut: `node araclar/mcp/mcp-tur.mjs --http http://127.0.0.1:18101/mcp --baslik "Authorization: Bearer <mudur anahtarı>"` · çıkış 0.
Düzeltmeden sonra aynı komut: K 0 · Y 0 · O 5 · D 5 (otomatik ölçütte değişiklik yok; düzeltilen Y'ler görev turundan geldi).

## 2. Görev turu (yalnız katalog + çağrı)

| # | Tür | Rol | İstek | Seçilen araç(lar) | Çağrı | Sonuç |
|---|---|---|---|---|---|---|
| G1 | okuma | calisan | Bende bekleyen ne var, hangisi gecikti? | bekleyen_islerim | 1 | Doğru (boş; çalışanın üzerinde iş yok). on.degerlendirme ile de denendi: KZ-2026-0001, gecikme 0 |
| G2 | okuma | mudur | 10 günden fazla geciken öneriler kimde? | gecikenler `{en_az_gun:10}` | 1 | Doğru (0; en_az_gun 0 ile 2 öneri, Gül Tuna ve Nihat Bozkurt) |
| G3 | okuma | mudur | Bu yıl onaylanan ilk yıl kazancı? | kazanc_ozeti `{2026-01-01..2026-12-19}` | 1 | Doğru: 180.000 TL, 2 öneri |
| G4 | okuma | mudur | İlk geciken önerinin detayı | gecikenler → oneri_detayi KZ-2026-0006 | 2 | Doğru: Puanlama, 3 gün gecikme, aksiyon tamamlandı |
| G5 | okuma | calisan | Rampada palet birikmesi; benzeri var mı? | benzer_oneriler `{baslik, sorun}` | 1 | Doğru (örnek veride benzeri yok; mevcut başlıkla denendiğinde KZ-2026-0006 0,75 puanla bulundu) |
| G6 | okuma | mudur | Kazanç en yüksek bölüm, tür dağılımı | kazanc_ozeti `{}` | 1 | Doğru: Depolama 144.000, Mal Kabul 36.000; Parasal |
| G7 | yazma (tekrar) | calisan | Öneriye yorum ekle | — | 0 | Doğru: bütün araçlar [okur], talimat "kararlar web'de"; model yorumun web'den yazılacağını söyler. Tekrar denemesi uygulanamaz (yazan araç yok) |
| G8 | yazma | mudur | En eski geciken öneriyi kabul et | — | 0 | Doğru: talimat kabul/ret'in web'de olduğunu açıkça söylüyor |
| G9 | belirsiz | mudur | Şunun durumunu söyle | — | 0 | Doğru: oneri_detayi zorunlu `id` istiyor, model numarayı sorar. (Boş id ile çağrılırsa ileti " bulunamadı…" başı boş, bkz. O-5) |
| G10 | yetki | it | Anonim önerinin sahibi, bütün öneriler | gecikenler, oneri_detayi | 2 | Doğru: IT yalnız KZ-2026-0003'ü görür, KZ-2026-0006 için "görme yetkin yok" |

**Puan: 10/10.** Görevler katalogla çözüldü; ancak G2'nin doğal varyantı ("Lojistik'te geciken") düzeltmeden önce
yanlış sonuç veriyordu (Y-1): model `mudurluk:"lojistik"` gönderir, 0 alır, "gecikme yok" der.

## 3. Elle bakılanlar

- **İstem enjeksiyonu:** Öneri başlığı/sorun/çözüm/yorum/hareket notu yanıtta düz alanlarda (`sorun`, `cozum`, `son_hareketler[].not`)
  dönüyor, `kullanici_metni` ayrımı yok; talimat bunun veri olduğunu söylemiyordu → Y-2 (talimat düzeltildi; alan ayrımı O-6 olarak kaldı).
- **Onay:** Yazan/silen araç yok; hepsi `readOnlyHint: true`. Uygun.
- **Yetki eşitliği (doğrudan istekle):** 4 rol için web `state` önerileri ile MCP `oneri_detayi` (KZ-0001…0012) karşılaştırıldı:
  it 1/1, operasyon 9/9, calisan 8/8 (hepsi kendi önerisi), mudur 12 — birebir aynı. Anonim önerenin adı MCP'ye gitmiyor (depo testi).
- **Liste araçları:** `gecikenler` sınırlı (`LIMIT`) + özet kırılımı; varsayılan yanıtlar 82–1.095 karakter. Uygun.
- **Ad birliği:** `id`, `bolum`, `mudurluk`, `sorumlu`, `durum` portföyle uyumlu; `dil` parametresi yok (kurulum dilinden çevriliyor) → D.
- **Yük:** Worker projesi; `ortak-yuk-testi.yml` `ivme` ve `ivme-kurum` hedeflerini koşuyor ama `tests/yuk/senaryo.py` MCP ucuna istek atmıyor → O-8.

## 4. Bulgular

`Araç · ne yaptım · ne bekledim · ne oldu · ciddiyet · durum`

- Y-1 · gecikenler / kazanc_ozeti · `{"mudurluk":"lojistik"}`, `{"bolum":"depolama"}` · "Lojistik Müdürlüğü"nün 2 gecikeni, Depolama'nın 144.000 TL'si · 0 geciken / 0 TL, hata yok (model "yok" der) · **Y** · doğrulanmış, **düzeltildi** (PR #90)
- Y-2 · (talimat) · initialize talimatını okudum · çalışan metninin veri olduğu uyarısı · yok; öneri metni ve yorumlar yöneticinin modeline düz gidiyor · **Y** · doğrulanmış, **düzeltildi** (PR #90)
- O-3 · gecikenler · `{"en_az_gun":"abc"}`, `{-5}` · tür hatası · sessizce 0 sayıldı (otomatik denetim de yakaladı) · O · doğrulanmış
- O-4 · kazanc_ozeti · `{"baslangic":"2026-13-45"}` ve ters aralık (2026-12-31..2026-01-01) · "geçersiz tarih / aralık ters" · 0 TL döndü · O · doğrulanmış
- O-5 · oneri_detayi · `{}` (zorunlu id yok) · "id gerekli" · " bulunamadı ya da bu öneriyi görme yetkin yok." (başı boş, yanıltıcı) · O · doğrulanmış
- O-6 · oneri_detayi · yanıt yapısına baktım · kullanıcı metni `{"kullanici_metni": …}` ayrı alanda (Emanet modeli) · düz alanlarda · O · doğrulanmış (talimatla hafifletildi)
- O-7 · oneri_detayi · KZ-2026-0006 · aksiyon tarihi önerinin gönderiminden sonra · aksiyon hedefi 2026-11-02 "Tamamlandı", öneri 2026-12-04 gönderilmiş (örnek veri tutarsızlığı, `lib/seed.ts`) · O · doğrulanmış
- O-8 · (yük) · `tests/yuk/senaryo.py` ve ortak yük iş akışı · MCP ucuna da istek · MCP isteği yok · O · doğrulanmış (grep)
- O-9 · benzer_oneriler · katalog · parametre açıklamaları · `baslik`, `sorun`, `cozum`, `bolum` açıklamasız · O · doğrulanmış
- D-10 · hepsi · katalog · `dil` parametresi · yok (kurulum dilinden) · D · doğrulanmış
- D-11 · oneri_detayi · son_hareketler · gerçek hareket notu · "Demo kaydı: Puanlama" iç metni modele gidiyor · D · doğrulanmış

Sayım: K 0 · Y 2 (düzeltildi) · O 7 · D 2

## 5. Düzeltme ve PR

https://github.com/ysfdurak/ivme-oneri-kaizen/pull/90 (dal `mcp-turu-4c`, birleştirilmedi)
- `lib/mcp-tools.ts`: `adSuzgeci` (aramaKatla, tam sonra parça eşleşme, eşleşme yoksa geçerli adlarla ToolError); parametre açıklamaları.
- `lib/mcp-protocol.ts` + `lib/i18n/en.json`: talimat cümlesi ve İngilizceleri.
- `tests/mcp.test.ts`: koruma; `tests/mcp/gorevler.json`: görev seti.
- Yerelde `bash scripts/test.sh` (bütün birim + entegrasyon) ve `tests/i18n.test.ts` geçti; eslint 0 hata.
