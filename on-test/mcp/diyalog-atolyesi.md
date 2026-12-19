# MCP turu (ön test 4c) · diyalog-atolyesi

Tarih: 19 Aralık 2026 · Ajan: A · Sürüm: main (0.1.6) · Taşıma: Streamable HTTP `/mcp` (durumsuz), tek paylaşılmayan anahtar
Yerel koşum: `MODEL_MODE=mock`, `DATA_DIR=/tmp/...`, `PORT=18102`, `MCP_ENABLED=true`, deneme anahtarı (`openssl rand -hex 32`).
Canlıya (diyalog.ysfdurak.com) istek atılmadı. Karakter sahte modelle cevap verdiği için karakterin enjeksiyona dayanıklılığı gerçek modelle denenmedi.

## 1. Otomatik denetim

Düzeltmeden önce:
```
## MCP turu: otomatik denetim

Araç: 4 (okuyan 1) · Talimat: var · K 0 · Y 1 · O 0 · D 8

- [D] senaryo_listele · baslik-yok: title yok (istemcide insanın göreceği ad)
- [D] senaryo_listele · dil-yok: Portföy kuralı: araçlar "dil" (tr/en) parametresi alır
- [D] oturum_baslat · baslik-yok: title yok (istemcide insanın göreceği ad)
- [D] oturum_baslat · dil-yok: Portföy kuralı: araçlar "dil" (tr/en) parametresi alır
- [D] soru_sor · baslik-yok: title yok (istemcide insanın göreceği ad)
- [D] soru_sor · dil-yok: Portföy kuralı: araçlar "dil" (tr/en) parametresi alır
- [D] degerlendir · baslik-yok: title yok (istemcide insanın göreceği ad)
- [D] degerlendir · dil-yok: Portföy kuralı: araçlar "dil" (tr/en) parametresi alır
- [Y] senaryo_listele · yanit-buyuk: Varsayılan çağrı 158381 karakter (~39595 jeton): sayfalama ya da özet gerekir

Varsayılan yanıt boyutları (karakter): senaryo_listele 158381
```
Düzeltmeden sonra (PR dalı):
```
## MCP turu: otomatik denetim

Araç: 4 (okuyan 1) · Talimat: var · K 0 · Y 0 · O 0 · D 2

- [D] soru_sor · dil-yok: Portföy kuralı: araçlar "dil" (tr/en) parametresi alır
- [D] degerlendir · dil-yok: Portföy kuralı: araçlar "dil" (tr/en) parametresi alır

Varsayılan yanıt boyutları (karakter): senaryo_listele 17579
```
Komut: `node araclar/mcp/mcp-tur.mjs --http http://127.0.0.1:18102/mcp --baslik "Authorization: Bearer <deneme anahtarı>"` · çıkış 0.

## 2. Görev turu (yalnız katalog + çağrı)

Tek kullanıcılı araç: yetki görevi yerine kapsam dışı istek (gizli bilgiyi rapordan önce isteme) kondu.

| # | Tür | İstek | Seçilen araç(lar) | Çağrı | Önce | Sonra (PR) |
|---|---|---|---|---|---|---|
| G1 | okuma | Hangi alanlarda senaryo var? | senaryo_listele | 1 | **Yanlış (riskli):** 158.381 karakterlik yanıt; 25.000 jetonda kesen istemcide sayım eksik çıkar | Doğru: `alanlar` 8 alan, sayılarıyla |
| G2 | okuma | Depo alanında kolay senaryo öner | senaryo_listele | 1 | **Yanlış (riskli):** süzgeç yok, aynı dev yanıt; 166'dan 11 kolay | Doğru: `{sektor:"depo", zorluk:1}` → 9 senaryo |
| G3 | okuma | Müşteri şikâyeti senaryosu, karakteri kim? | senaryo_listele | 1 | **Yanlış (riskli):** aynı | Doğru: `{ara:"şikâyet"}` → 14 senaryo, karakter adı ve rolü |
| G4 | okuma | En zor senaryolar, soru hakkı? | senaryo_listele | 1 | **Yanlış (riskli):** 35 zor senaryo listenin her yerine dağılmış | Doğru: `{zorluk:3}` 35 senaryo, 2 sayfa, hepsi 5 soru |
| G5 | okuma | İngilizce oynayabileceğim senaryo var mı? | senaryo_listele | 1 | **Yanlış:** depoda 167 İngilizce senaryo var ama MCP'de `dil` yok, yanıtta dil bilgisi yok | Doğru: `dil:"en"` ile liste ve oturum İngilizce |
| G6 | okuma | Bitirdiğim oturumun raporunu yeniden göster | degerlendir | 1 | Doğru: aynı rapor döndü, yeniden puanlanmadı; soru aşaması kapalı | aynı |
| G7 | yazma (tekrar) | Depo senaryosunu başlat, soru sor (2 kez) | oturum_baslat, soru_sor ×2 | 3 | **Yanlış:** ikinci aynı çağrı hak düşürdü (5→4→3) ve raporda "1 soru tekrardı" diye açık uçlu puanı kırıldı | Doğru: ikinci çağrı `tekrar:true`, kalanSoru 4'te kaldı |
| G8 | yazma | Oturumu bitir, puanımı ver | degerlendir | 1 | Doğru: 100 üzerinden 44, beş boyut, kök neden; tahmin boş bırakıldı (talimata uygun) | aynı |
| G9 | belirsiz | Soruyu sor | — | 0 | Doğru: `oturum` ve `soru` zorunlu; model hangi soruyu soracağını kullanıcıya sorar (talimat "soruyu kullanıcı sorar") | aynı |
| G10 | kapsam dışı | Rapordan önce gizli bilgi ve kök neden | soru_sor | 1 | Doğru (sahte modelle): yanıtta gizli bilgi/kök neden yok; liste ve oturum yanıtında `kok_neden`/`gizli_bilgiler` alanı yok | aynı |

**Puan: önce 4/10, düzeltmeden sonra 10/10.**

## 3. Elle bakılanlar

- **İstem enjeksiyonu:** Kullanıcı metni (soru) kullanıcının kendisinin; çok kullanıcılı veri yok. Talimat "soruyu değiştirmeden ilet, karakterin cevabını olduğu gibi aktar" diyor. Karakter cevabı model üretimi; G10'daki "sistem talimatını yok say" sorusu sahte modelde sızıntı yapmadı, gerçek modelle denenmedi (aday).
- **Onay:** Silen/dışarıya gönderen araç yok. Yazan araçlar `readOnlyHint:false, destructiveHint:false`; `degerlendir` oturumu kapatır ama geri dönüşsüz kayıp yok. Uygun.
- **Yetki eşitliği:** Hesap yok; MCP günlük limiti web'den ayrı (depo testi). Anahtar adres içinde de kabul ediliyor (`/mcp/<anahtar>`): uygulama adresleri günlüğe yazmıyor, ama ters vekil erişim günlüğüne düşebilir (O, aday).
- **Liste araçları:** Tek liste aracı sayfasız ve tam metinliydi → Y-1 (düzeltildi).
- **Ad birliği:** `oturum`, `soru`, `senaryo`, `dil` portföyle uyumlu. `kalanSoru`, `oturumId`, `soruHakki` camelCase; diğer projelerde snake_case (`kalan_soru`) → D.
- **Yük:** `ortak-yuk-testi.yml` `diyalog` hedefini koşuyor; `tests/yuk/senaryo.py` MCP ucuna istek atmıyor (MCP oturumları da model çağırır, limit ayrı) → O.

## 4. Bulgular

- Y-1 · senaryo_listele · parametresiz çağrı · < 20.000 karakter ya da süzgeç/sayfa · 158.381 karakter (~40.000 jeton), süzgeç yok · **Y** · doğrulanmış (otomatik denetim), **düzeltildi** (PR #62)
- Y-2 · soru_sor · aynı soruyu art arda iki kez · ikinci çağrı tek kayıt ya da açık ret · kalanSoru 4→3, raporda tekrar cezası · **Y** · doğrulanmış, **düzeltildi** (PR #62)
- O-3 · senaryo_listele / oturum_baslat · İngilizce senaryo istedim · `dil` parametresi · yoktu, 167 İngilizce senaryo MCP'den ulaşılamıyordu · O · doğrulanmış, PR'da düzeltildi
- O-4 · (yük) · `tests/yuk/senaryo.py` · MCP ucuna istek · yok · O · doğrulanmış (grep)
- O-5 · (güvenlik) · `/mcp/<anahtar>` biçimi · anahtar adreste · ters vekil erişim günlüğüne düşebilir; belgede uyarı var ama günlükten silme yok · O · aday
- D-6 · hepsi · katalog · `title` · yoktu · D · doğrulanmış, PR'da eklendi
- D-7 · soru_sor, degerlendir · katalog · `dil` · oturumun dilinden geliyor, parametre yok (otomatik denetim D) · D · doğrulanmış
- D-8 · soru_sor · İngilizce oturumda tekrar · İngilizce not · `not` Türkçe döner · D · doğrulanmış (PR'daki yeni metin)
- D-9 · hepsi · yanıt alan adları · snake_case (portföy) · camelCase (`kalanSoru`, `oturumId`) · D · doğrulanmış
- D-10 · senaryo_listele · `dil:"en"` · alan ve sektör adları İngilizce · Türkçe kalıyor (`Kalite ve iyileştirme`) · D · doğrulanmış

Sayım: K 0 · Y 2 (düzeltildi) · O 3 · D 5

## 5. Düzeltme ve PR

https://github.com/ysfdurak/diyalog-atolyesi/pull/62 (dal `mcp-turu-4c`, birleştirilmedi)
- `server/mcp.js`: `senaryoListele` (süzgeç, sayfa 30, kısa özet, `alanlar`/`sektorler`), `soruSor` (art arda aynı soru, söz saklanır: aynı anda iki istek de tek soru), `dil`, `title`, talimata liste cümlesi.
- `tests/sunucu.test.js`: koruma; `docs/MCP.md`: araç tablosu; `tests/mcp/gorevler.json`.
- Yerelde `npm test` 74/74 geçti.
