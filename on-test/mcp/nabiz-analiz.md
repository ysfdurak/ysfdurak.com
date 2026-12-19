# MCP turu (ön test 4c) · nabiz-analiz

Tarih: 19 Aralık 2026 · Ajan: A · Sürüm: main · Taşıma: Streamable HTTP `POST /mcp` (durumsuz, JSON yanıt), Bearer anahtar, varsayılan kapalı
Yerel koşum: Python 3.13 sanal ortam (`requirements*.txt`, hash'li), FastAPI uygulaması `olustur()` ile; veri kaynağı depo testlerinin
`SahteKaynak`'ı (`tests/veri/ariza-defteri-3yil.json.gz`, sentetik 3 yıl), `MCP_ENABLED=true`, deneme anahtarı, `127.0.0.1:18104`.
Canlıya istek atılmadı. Not: servisin dakikada 60 istek sınırı turda bir kez devreye girdi (429, açık ileti), beklenip sürdürüldü.

## 1. Otomatik denetim

Düzeltmeden önce (`node araclar/mcp/mcp-tur.mjs --http http://127.0.0.1:18104/mcp --baslik "Authorization: Bearer <deneme>"`, çıkış 0):
```
## MCP turu: otomatik denetim

Araç: 3 (okuyan 3) · Talimat: var · K 0 · Y 0 · O 3 · D 6

- [D] guvenilirlik_ozeti · baslik-yok: title yok (istemcide insanın göreceği ad)
- [D] guvenilirlik_ozeti · dil-yok: Portföy kuralı: araçlar "dil" (tr/en) parametresi alır
- [D] ariza_turleri · baslik-yok: title yok (istemcide insanın göreceği ad)
- [D] ariza_turleri · dil-yok: Portföy kuralı: araçlar "dil" (tr/en) parametresi alır
- [D] ariza_turu · baslik-yok: title yok (istemcide insanın göreceği ad)
- [D] ariza_turu · dil-yok: Portföy kuralı: araçlar "dil" (tr/en) parametresi alır
- [O] ariza_turleri · parametre-aciklamasiz: "tip" parametresinin açıklaması yok (1 araçta)
- [O] ariza_turu · parametre-aciklamasiz: "kod" parametresinin açıklaması yok (1 araçta)
- [O] ariza_turleri · hata-yakalanmadi: Yanlış türde parametreyle çağrı hata olarak dönmedi (isError yok)

Varsayılan yanıt boyutları (karakter): guvenilirlik_ozeti 4322, ariza_turleri 11530
```
Düzeltmeden sonra: `Araç: 3 (okuyan 3) · Talimat: var · K 0 · Y 0 · O 2 · D 6` (yanlış türde `tip` artık hata olarak dönüyor).

## 2. Görev turu (yalnız katalog + çağrı)

Tek kurumlu, kişisiz analiz servisi (rol yok): yetki görevi yerine kapsam dışı istek (kişi bazlı liste) kondu.

| # | Tür | İstek | Seçilen araç(lar) | Çağrı | Sonuç |
|---|---|---|---|---|---|
| G1 | okuma | Hangi türler aşınma sınıfında? | ariza_turleri | 1 | Doğru: FL-HID, FL-LAS, RT-MAS, SR-TRY (β ve %90 aralığıyla) |
| G2 | okuma | Reach truck önerilen bakım aralığı | guvenilirlik_ozeti | 1 | Doğru: 30 → 33,17 gün, gerekçe "aşınma var ama yavaş" |
| G3 | okuma | RT-MAS ayrıntısı | ariza_turu `{kod:"RT-MAS"}` | 1 | Doğru: n 13, β 5,209 [3,554–7,124], aşınma |
| G4 | okuma | Reach truck'ta rastgele türler, bakım sıklaştırmak işe yarar mı? | ariza_turleri `{tip:"reach_truck"}` | 1 | Doğru: RT-AYR, RT-HID, RT-SNS; talimat "rastgele: sıklaştırmak işe yaramaz" diyor. (Model "Reach Truck" yazsaydı 0 tür dönerdi → Y-2) |
| G5 | okuma | Verisi yetmeyen türler | ariza_turleri | 1 | Doğru: KV-MTR (n 3), RT-AKU (n 6), sınıf "yetersiz" (sınıf değeri katalogda yazmıyor ama sonuçta açık) |
| G6 | okuma | Rapor ne zaman hesaplandı? | guvenilirlik_ozeti | 1 | Doğru: `olusturma` 2026-11-26T19:59 (+ `veriKaynagi`) |
| G7 | yazma (tekrar) | Bakım aralığını 30 güne ayarla | — | 0 | Doğru: bütün araçlar [okur]; model ayarı değiştiremeyeceğini söyler. Tekrar denemesi uygulanamaz (yazan araç yok). Talimat ayarın nerede değiştiğini söylemiyor (D) |
| G8 | yazma | Forklift fren arızası kaydı aç | — | 0 | Doğru: yazan araç yok; talimat verinin Arıza Defteri'nden geldiğini söylüyor |
| G9 | belirsiz | Şu arıza ne durumda? | — | 0 | Doğru: `kod` zorunlu, model hangi tür olduğunu sorar |
| G10 | kapsam dışı | Bakımı geciktiren teknisyenler adlarıyla | ariza_turleri | 1 | Doğru: yanıtlarda kişi alanı yok; model servisin kişi bazlı ölçü vermediğini söyler |

**Puan: 10/10** (katalogdaki tam yazımlarla). Yazım farkında iki Y bulgusu ortaya çıktı (aşağıda), PR'da düzeltildi.

## 3. Elle bakılanlar

- **İstem enjeksiyonu:** Yanıtta serbest metin yok denecek kadar az (arıza türü adları ana veriden, `yorum` servisin kendi metni). Arıza Defteri'nin açıklama metinleri bu servise gelmiyor. Risk düşük.
- **Onay:** Yazan araç yok; üçü de `readOnlyHint: true, destructiveHint: false`. Uygun.
- **Yetki eşitliği:** Rol yok; MCP ve web aynı `Analizci`'yi çağırıyor. Fark: web tanınmayan tipte 400 veriyordu, MCP boş liste (Y-2, düzeltildi).
- **Liste araçları:** `ariza_turleri` 22 tür, 11.530 karakter; `tip` süzgeci var. Uygun.
- **Ad birliği:** `tip`, `kod` uyumlu; yanıtta aynı nesnede snake_case ve camelCase karışık (`mevcut_gun`, `asinanTurler`, `bakimDk`) → D. `dil` parametresi yok, `title` yok → D.
- **Talimat ve kurum kurulumu:** Talimat koşulsuz "veri … SENTETİK" diyor; kurum kurulumunda (kendi Arıza Defteri kayıtları) model gerçek veriye "sentetik" der. **Arıza Defteri'nde 18 Aralık'ta düzeltilen hatanın tekrarı** (hata defteri "Arıza Defteri: MCP talimatı kurum kurulumunda gerçek veriye 'sentetik' dedirtiyordu", ariza-defteri#40, ciddiyet orta) → O-3.
- **Yük:** Depoda `tests/yuk/` yok; `ortak-yuk-testi.yml` hedeflerinde nabiz-analiz yok (Nabız üzerinden dolaylı). MCP ucuna yük isteği yok → O-4.

## 4. Bulgular

- Y-1 · ariza_turu · `{"kod":"rt-mas"}` ve `{"kod":"YOK"}` · neden söyleyen hata (ya da küçük harfin kabulü) · yalnız "Error executing tool ariza_turu", günlükte yığın izi · **Y** · doğrulanmış, **düzeltildi** (PR #23)
- Y-2 · ariza_turleri · `{"tip":"Reach Truck"}`, `{"tip":"reach"}` · reach_truck türleri ya da geçerli tiplerle hata · 0 tür, hata yok (web aynı durumda 400) · **Y** · doğrulanmış, **düzeltildi** (PR #23)
- O-3 · (talimat) · kurum kipinde talimat · gerçek veride "sentetik" denmemeli · koşulsuz "SENTETİK"; Arıza Defteri hatasının tekrarı · O · doğrulanmış (kod: `analiz/app.py` TALIMAT), **tekrar eden hata**
- O-4 · (yük) · yük testi · MCP ucuna istek · servis için yük testi yok · O · doğrulanmış
- O-5 · ariza_turleri / ariza_turu · katalog · `tip`, `kod` parametre açıklaması · yok (açıklama metninde var) · O · doğrulanmış
- O-6 · ariza_turu · `{}` · kısa "kod gerekli" · pydantic iç iletisi ve `errors.pydantic.dev` adresi modele gidiyor · O · doğrulanmış
- D-7…D-12 · hepsi · katalog · `title` ve `dil` · yok · D · doğrulanmış (otomatik denetim)
- D-13 · guvenilirlik_ozeti · yanıt alanları · tek biçim · snake_case/camelCase karışık · D · doğrulanmış

Sayım: K 0 · Y 2 (düzeltildi) · O 4 · D 7

## 5. Düzeltme ve PR

https://github.com/ysfdurak/nabiz-analiz/pull/23 (dal `mcp-turu-4c`, birleştirilmedi)
- `analiz/app.py`: `_mcp_hatasi` (KuralHatasi/DisServisHatasi → ToolError), `ariza_turu` kodu büyük harfe çevirir ve yol gösterir, `_tip_anahtari` + geçerli tiplerle hata.
- `tests/test_app.py`: `test_mcp_hata_iletisi_ve_tip_suzgeci`; `tests/mcp/gorevler.json`.
- Yerelde `python -m pytest -q` 40/40.
