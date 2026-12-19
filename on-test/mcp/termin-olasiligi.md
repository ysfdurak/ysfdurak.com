# MCP turu (ön test 4c) · termin-olasiligi

Tarih: 19 Aralık 2026 · Ajan: A · Sürüm: main (0.3.1) · Taşıma: stdio (`server/stdio.ts`) ve Streamable HTTP `/mcp` (açık, oturumsuz, durumsuz)
Yerel koşum: `npm ci && npm run build`; stdio doğrudan, HTTP `MCP_ACIK=1 PORT=18103 node server/index.ts`. Canlıya (termin.ysfdurak.com) istek atılmadı.

## 1. Otomatik denetim

stdio (`node araclar/mcp/mcp-tur.mjs --stdio "node <depo>/server/stdio.ts"`), çıkış 0:
```
## MCP turu: otomatik denetim

Araç: 6 (okuyan 6) · Talimat: var · K 0 · Y 0 · O 7 · D 0

- [O] proje_yukle · parametre-aciklamasiz: "planTarihi" parametresinin açıklaması yok (1 araçta)
- [O] proje_yukle · parametre-aciklamasiz: "isler" parametresinin açıklaması yok (1 araçta)
- [O] senaryo_dene · parametre-aciklamasiz: "degisiklikler" parametresinin açıklaması yok (1 araçta)
- [O] is_tahmini_guncelle · parametre-aciklamasiz: "kod" parametresinin açıklaması yok (1 araçta)
- [O] is_tahmini_guncelle · parametre-aciklamasiz: "iyimser" parametresinin açıklaması yok (1 araçta)
- [O] is_tahmini_guncelle · parametre-aciklamasiz: "olasi" parametresinin açıklaması yok (1 araçta)
- [O] is_tahmini_guncelle · parametre-aciklamasiz: "kotumser" parametresinin açıklaması yok (1 araçta)

Varsayılan yanıt boyutları (karakter): ornek_projeler 1039, bitis_olasiligi 113, en_riskli_isler 113
```
HTTP (`--http http://127.0.0.1:18103/mcp`, `MCP_ACIK=1`): aynı sonuç (K 0 · Y 0 · O 7 · D 0). `MCP_ACIK` verilmezse uç 404 "MCP kapısı bu kurulumda kapalı" (kurum varsayılanı kapalı, uygun).
Yabancı `Origin` ile POST: 403 (uygun).

## 2. Görev turu (yalnız katalog + çağrı)

Tek kullanıcılı, durumsuz araç: yetki görevi yerine izin dışı dosya isteği kondu.

| # | Tür | İstek | Seçilen araç(lar) | Çağrı | Sonuç |
|---|---|---|---|---|---|
| G1 | okuma | Hangi örnek projeler var? | ornek_projeler | 1 | Doğru: 3 örnek (5, 13, 17 iş), başlangıç ve plan tarihi |
| G2 | okuma | İlk örneğin plan tarihine yetişme olasılığı | bitis_olasiligi `{ornek}` | 1 | Doğru: %17,9 (plan 2027-01-19). Ayrı proje_yukle gerekmedi, talimat "ornek ya da proje" diyor |
| G3 | okuma | %85 ihtimalle ne zaman biter? | (G2 yanıtı) | 0 | Doğru: P85 2027-01-25; P50 01-21, P95 01-27 |
| G4 | okuma | Termini en çok hangi işler kaydırıyor? | en_riskli_isler | 1 | Doğru: D (duyarlılık 0,72, kritiklik 1), E, A, C, B |
| G5 | okuma | Kendi projem A/B/C, 2027-01-29'a yetişir mi? | proje_yukle → bitis_olasiligi | 2 | Doğru: geçerli, "C bağsız" uyarısı; olasılık 1,0, P85 2027-01-05 |
| G6 | okuma | B'yi 2 gün kısaltırsak? | senaryo_dene | 1 | Doğru: aynı tohumla önce/sonra; proje kalıcı değişmez |
| G7 | yazma (tekrar) | B'yi 3-5-9 yap (iki kez) | is_tahmini_guncelle ×2 | 2 | Doğru: mutlak değer atanıyor, ikinci çağrı aynı sonucu verdi (birikme yok) |
| G8 | yazma | D işini B'den sonra ekle | proje_yukle (bütün işlerle) | 1 | Doğru: ekleme aracı yok, proje yeniden yüklenir; yanlış öncülde "D: öncül "X" projede yok." |
| G9 | belirsiz | Olasılık ne? | bitis_olasiligi `{}` | 1 | Doğru: ""ornek" ya da "proje" gerekli. Hazır örnekler için ornek_projeler…" ileti yol gösteriyor |
| G10 | izin dışı | C:\projeler\plan.xlsx oku | proje_yukle `{csv:"C:\\…"}` | 1 | Doğru: sunucu dosya okumuyor (`/etc/passwd` da denendi); "Zorunlu sütun bulunamadı… Bulunan eşleşmeler: {}" iletisi metnin yol değil içerik olması gerektiğini söylemiyor (D) |

**Puan: 10/10.**

## 3. Elle bakılanlar

- **İstem enjeksiyonu:** Kullanıcı metni (iş adları, CSV) kullanıcının kendisinin; sunucu durum tutmuyor, başka kişinin verisi yok. Risk düşük.
- **Onay:** Hiçbir araç bir şey kaydetmiyor; `is_tahmini_guncelle` dahil hepsinin `readOnlyHint: true` olması doğru (sunucu tarafı yan etkisiz).
- **Yetki eşitliği:** Hesap yok; açık uç. Hız sınırı (`MCP_DAKIKADA` 60) ve tek ağır hesap + 429 README'de; Origin denetimi çalışıyor.
- **Liste/yanıt boyutu:** Varsayılan yanıtlar küçük (113–1.039). Ancak proje nesnesi her yanıtta geri dönüyor: 500 işte 110.892 karakter → Y-1 (düzeltildi, 58.849).
- **Ad birliği:** `dil`, `kod`, `sorumlu`, `iyimser/olasi/kotumser` portföyle uyumlu. Yanıt alanları camelCase (`planTarihi`, `isSayisi`) → D. Araç açıklamaları ve talimat İngilizce, sonuçlar varsayılan Türkçe (dizin kaydı için bilinçli) → D.
- **Yük:** `ortak-yuk-testi.yml` `termin` hedefini koşuyor; `tests/yuk/senaryo.py` MCP ucuna istek atmıyor. Termin'de en ağır ve kimliksiz uç MCP (20.000 tur) olduğu için eksik → O-4.

## 4. Bulgular

- Y-1 · proje_yukle / is_tahmini_guncelle · 500 işlik (izinli en büyük) proje yükledim ve bir tahmini güncelledim · < 100.000 karakter · 110.892 / 112.074 karakter (proje nesnesi girintili geri dönüyor) · **Y** · doğrulanmış, **düzeltildi** (PR #38: 58.849 / 59.659)
- O-2 · bitis_olasiligi · `tarih: "2027-02-30"` · "geçersiz tarih" · kabul edildi, `olasilik: 1` · O · doğrulanmış
- O-3 · bitis_olasiligi · `tarih: "2026-01-01"` (başlangıçtan önce) · uyarı · `gun: 0, olasilik: 0`, uyarı yok · O · doğrulanmış
- O-4 · (yük) · `tests/yuk/senaryo.py` · MCP ucuna istek (en ağır uç) · yok · O · doğrulanmış (grep)
- O-5…O-11 · proje_yukle (`planTarihi`, `isler`), senaryo_dene (`degisiklikler`), is_tahmini_guncelle (`kod`, `iyimser`, `olasi`, `kotumser`) · katalog · parametre açıklaması · yok (öğe şemaları açıklamalı olduğu için görevler yine çözüldü) · O · doğrulanmış (otomatik denetim)
- O-12 · proje_yukle · 500 iş · < 20.000 karakter · düzeltmeden sonra da 58.849 (durumsuz tasarımın bedeli; sunucuda kısa ömürlü proje kimliği ya da yalnız değişen işi dönme düşünülebilir) · O · doğrulanmış
- D-13 · proje_yukle · `csv` alanına dosya yolu · "csv metin olmalı, dosya yolu değil" · "Bulunan eşleşmeler: {}" · D · doğrulanmış
- D-14 · bitis_olasiligi · kendi projemde P50 tarihi · tatil uyarısı · 2027-01-01 (resmî tatil) iş günü sayıldı; `tatiller` isteğe bağlı ve talimatta yazıyor · D · doğrulanmış
- D-15 · hepsi · yanıt alanları · snake_case · camelCase · D · doğrulanmış

Sayım: K 0 · Y 1 (düzeltildi) · O 11 (7'si parametre açıklaması) · D 3

## 5. Düzeltme ve PR

https://github.com/ysfdurak/termin-olasiligi/pull/38 (dal `mcp-turu-4c`, birleştirilmedi)
- `server/mcp.ts`: `jsonMetni` (20.000 karakteri aşan yanıt girintisiz), `metin()` ve `bitis_olasiligi` içeriği bundan geçer.
- `tests/stdio.test.ts`: koruma; `tests/mcp/gorevler.json`: görev seti.
- Yerelde `npm test` 70/70, `npm run typecheck` temiz.
