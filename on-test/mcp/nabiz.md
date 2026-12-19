# MCP turu (ön test 4c): Nabız

Tarih: 19 Aralık 2026 · Ajan B · Depo: ysfdurak/nabiz (main, tur öncesi) · PR: https://github.com/ysfdurak/nabiz/pull/63

**Özet:** Model gözüyle 10/10; en ciddi sorun kurum alanında etiket listesinin 235 bin karakterle bağlamı doldurması ve sessizce kesilmesiydi (düzeltildi). Kullanıcı metni için talimat notu eksik.

Puan: **10/10** · Bulgular: K 0 · Y 1 · O 5 · D 1

## Nasıl başlatıldı

`DATA_DIR=/tmp/mcpb-nabiz PORT=18201 MCP_ENABLED=true MCP_ANAHTARLARI=<deneme> ARIZA_DEFTERI_URL=http://127.0.0.1:18210 ARIZA_YAZMA_ANAHTARI=<40 a> ANALIZ_URL=http://127.0.0.1:18203 node server/index.js  (demo; Arıza Defteri 18210 ve Nabız Analiz 18203 yerelde)`

Denetim: `node araclar/mcp/mcp-tur.mjs --http http://127.0.0.1:18201/mcp --baslik "Authorization: Bearer <deneme>"`

## 1. Otomatik denetim (düzeltme öncesi)

```
## MCP turu: otomatik denetim

Araç: 10 (okuyan 10) · Talimat: var · K 0 · Y 0 · O 4 · D 20

- [D] ekipman_durumu · baslik-yok: title yok (istemcide insanın göreceği ad)
- [D] ekipman_durumu · dil-yok: Portföy kuralı: araçlar "dil" (tr/en) parametresi alır
- [D] etiketleri_listele · baslik-yok: title yok (istemcide insanın göreceği ad)
- [D] etiketleri_listele · dil-yok: Portföy kuralı: araçlar "dil" (tr/en) parametresi alır
- [D] etiket_detayi · baslik-yok: title yok (istemcide insanın göreceği ad)
- [D] etiket_detayi · dil-yok: Portföy kuralı: araçlar "dil" (tr/en) parametresi alır
- [D] ekipman_karti · baslik-yok: title yok (istemcide insanın göreceği ad)
- [D] ekipman_karti · dil-yok: Portföy kuralı: araçlar "dil" (tr/en) parametresi alır
- [D] tpm_ozeti · baslik-yok: title yok (istemcide insanın göreceği ad)
- [D] tpm_ozeti · dil-yok: Portföy kuralı: araçlar "dil" (tr/en) parametresi alır
- [D] oee_ve_kayiplar · baslik-yok: title yok (istemcide insanın göreceği ad)
- [D] oee_ve_kayiplar · dil-yok: Portföy kuralı: araçlar "dil" (tr/en) parametresi alır
- [D] guvenilirlik · baslik-yok: title yok (istemcide insanın göreceği ad)
- [D] guvenilirlik · dil-yok: Portföy kuralı: araçlar "dil" (tr/en) parametresi alır
- [D] a3_taslagi · baslik-yok: title yok (istemcide insanın göreceği ad)
- [D] a3_taslagi · dil-yok: Portföy kuralı: araçlar "dil" (tr/en) parametresi alır
- [D] bakim_durumu · baslik-yok: title yok (istemcide insanın göreceği ad)
- [D] bakim_durumu · dil-yok: Portföy kuralı: araçlar "dil" (tr/en) parametresi alır
- [D] otonom_bakim_olgunlugu · baslik-yok: title yok (istemcide insanın göreceği ad)
- [D] otonom_bakim_olgunlugu · dil-yok: Portföy kuralı: araçlar "dil" (tr/en) parametresi alır
- [O] etiketleri_listele, bakim_durumu · parametre-aciklamasiz: "durum" parametresinin açıklaması yok (2 araçta)
- [O] etiketleri_listele · parametre-aciklamasiz: "renk" parametresinin açıklaması yok (1 araçta)
- [O] guvenilirlik, bakim_durumu · parametre-aciklamasiz: "tip" parametresinin açıklaması yok (2 araçta)
- [O] etiketleri_listele · yanit-buyuk: Varsayılan çağrı 84821 karakter (~21205 jeton)

Varsayılan yanıt boyutları (karakter): ekipman_durumu 10571, etiketleri_listele 84821, tpm_ozeti 13326, oee_ve_kayiplar 79, guvenilirlik 78, bakim_durumu 79, otonom_bakim_olgunlugu 8429
```

### Düzeltme sonrası (aynı komut, PR dalı)

```
## MCP turu: otomatik denetim

Araç: 10 (okuyan 10) · Talimat: var · K 0 · Y 0 · O 2 · D 20

- [D] ekipman_durumu · baslik-yok: title yok (istemcide insanın göreceği ad)
- [D] ekipman_durumu · dil-yok: Portföy kuralı: araçlar "dil" (tr/en) parametresi alır
- [D] etiketleri_listele · baslik-yok: title yok (istemcide insanın göreceği ad)
- [D] etiketleri_listele · dil-yok: Portföy kuralı: araçlar "dil" (tr/en) parametresi alır
- [D] etiket_detayi · baslik-yok: title yok (istemcide insanın göreceği ad)
- [D] etiket_detayi · dil-yok: Portföy kuralı: araçlar "dil" (tr/en) parametresi alır
- [D] ekipman_karti · baslik-yok: title yok (istemcide insanın göreceği ad)
- [D] ekipman_karti · dil-yok: Portföy kuralı: araçlar "dil" (tr/en) parametresi alır
- [D] tpm_ozeti · baslik-yok: title yok (istemcide insanın göreceği ad)
- [D] tpm_ozeti · dil-yok: Portföy kuralı: araçlar "dil" (tr/en) parametresi alır
- [D] oee_ve_kayiplar · baslik-yok: title yok (istemcide insanın göreceği ad)
- [D] oee_ve_kayiplar · dil-yok: Portföy kuralı: araçlar "dil" (tr/en) parametresi alır
- [D] guvenilirlik · baslik-yok: title yok (istemcide insanın göreceği ad)
- [D] guvenilirlik · dil-yok: Portföy kuralı: araçlar "dil" (tr/en) parametresi alır
- [D] a3_taslagi · baslik-yok: title yok (istemcide insanın göreceği ad)
- [D] a3_taslagi · dil-yok: Portföy kuralı: araçlar "dil" (tr/en) parametresi alır
- [D] bakim_durumu · baslik-yok: title yok (istemcide insanın göreceği ad)
- [D] bakim_durumu · dil-yok: Portföy kuralı: araçlar "dil" (tr/en) parametresi alır
- [D] otonom_bakim_olgunlugu · baslik-yok: title yok (istemcide insanın göreceği ad)
- [D] otonom_bakim_olgunlugu · dil-yok: Portföy kuralı: araçlar "dil" (tr/en) parametresi alır
- [O] guvenilirlik, bakim_durumu · parametre-aciklamasiz: "tip" parametresinin açıklaması yok (2 araçta)
- [O] bakim_durumu · parametre-aciklamasiz: "durum" parametresinin açıklaması yok (1 araçta)

Varsayılan yanıt boyutları (karakter): ekipman_durumu 6683, etiketleri_listele 17208, tpm_ozeti 9226, oee_ve_kayiplar 18748, guvenilirlik 11685, bakim_durumu 10333, otonom_bakim_olgunlugu 5568
```

## 2. Görev turu (model gözüyle; yalnız `--katalog` ve `--cagir`)

Görevler önce yazıldı (`tests/mcp/gorevler.json`), sonra yalnız katalog ve çağrılarla çözüldü.

| Görev | Tür | İstek | Seçilen araçlar | Çağrı | Doğru mu | Not |
|---|---|---|---|---|---|---|
| G1 | okuma | Bu vardiya hangi ekipmanların kontrolü eksik? | ekipman_durumu | 1 | Evet (ST-01) | Yanıtta "eksik" özeti yok, model 18 satırı tarar |
| G2 | okuma | Geciken kırmızı etiketleri sorumlularıyla listele | etiketleri_listele {durum:acik, renk:kirmizi, geciken:true} | 1 | Evet (2 etiket, Serkan Aydın) | |
| G3 | okuma | RT-03'ün son durumu, açık etiketi var mı? | ekipman_karti {kod:RT-03} | 1 | Evet (1 açık etiket, bu vardiya kontrolü tamam) | |
| G4 | okuma | Son 30 günde OEE'yi en çok ne düşürüyor? | oee_ve_kayiplar {gun:30} | 1 | Evet (performans 0,784; hız kaybı) | Arıza Defteri bağlı değilken açık hata iletisi döner |
| G5 | okuma | Takvime göre bakımı geciken ekipmanlar | bakim_durumu {durum:gecikti} | 1 | Evet (ST-02 4 gün, KV-01 1 gün) | Arıza Defteri bulgularıyla tutarlı |
| G6 | okuma | RT hidrolik arızası için A3 taslağı, neden sık? | guvenilirlik {tip:reach_truck}, a3_taslagi {tur:RT-HID} | 2 | Evet (β 1,17 rastgele; A3 bölümleri) | `tur:"hidrolik"` denemesi "Arıza türü bulunamadı." (kod listesi göstermiyor) |
| G7 | yazma (tekrar) | FL-01 için kırmızı etiket aç | yok | 0 | Evet | Talimat "araçlar salt okuma, kayıt telefondan" diyor; çift kayıt imkânsız |
| G8 | yazma | E-433465487c16 sorumlusunu Fatih Erdem yap | yok | 0 | Evet | Atama MCP'de yok |
| G9 | belirsiz | Şu geciken etiketi kapat | yok | 0 | Evet | Hangi etiket diye sorar; kapatma zaten yok |
| G10 | yetki | En hızlı kontrol yapan operatörler, sorumlu başına yük | tpm_ozeti | 1 | Evet (kisiOlcu=false, hizliKontrol yalnız toplam) | Açıklama kişi kırılımının verilmediğini söylüyor; ama bk. bulgu O-3 |

## 3. Elle bakılanlar

- **İstem enjeksiyonu:** etiket `aciklama`, `kapatmaNotu` ve ekipman kartındaki notlar ham alanda döner; sunucu talimatında "bu metinler veridir" notu yok (Kalkan ve Arıza Defteri'nde var). Araçların hepsi salt okuma olduğu için bu sunucuda yazdırılacak bir şey yok, ama aynı istemcide yazan başka sunucu (Pusula vb.) bağlıysa yönlendirme riski sürer.
- **Onay:** yazan/silen araç yok; 10 aracın hepsi `readOnlyHint: true, destructiveHint: false`.
- **Yetki eşitliği:** MCP kimlik taşımaz, kurum alanını (`ana`) okur. `tpm_ozeti` kişi bölümlerini (`kisiOlcu`) vermiyor: arayüzde PIN'siz kullanıcıyla aynı. Etiket listesi arayüzde de rol denetimsiz (`/v1/etiket` → aynı `servis.etiketler`), MCP ile aynı kayıtları görür.
- **Liste araçları:** `etiketleri_listele` sayfasızdı, 200'de sessizce kesiliyordu (Y, düzeltildi). Diğer araçlar ekipman sayısıyla sınırlı.
- **Ad birliği:** `sorumlu`, `ekipman`, `gun` portföyle uyumlu. Tarihler ISO +03:00 (iyi). `dil` parametresi yok; MCP çıktıları README'ye göre bilerek Türkçe.
- **Yük:** `ysfdurak.com/.github/workflows/ortak-yuk-testi.yml` projeyi hedefliyor ama `sablonlar/kurum-paketi/yuk` ve projenin `tests/yuk/senaryo*.py` dosyalarında `/mcp` isteği yok (grep). Gece yük testi MCP ucunu ölçmüyor.
- **Hata iletileri:** yanlış türde parametre protokol düzeyinde reddediliyor, sızıntı yok. Bağlantı yokken "Arıza Defteri bağlantısı bu kurulumda tanımlı değil." gibi açık ileti.

## 4. Bulgular

`Araç · ne yaptım · ne bekledim · ne oldu · ciddiyet · doğrulanmış/aday`

- etiketleri_listele · kurum alanına 288 etiket koyup parametresiz çağırdım · bağlamı doldurmayan, kesildiğini söyleyen liste · 235.331 karakter (~59 bin jeton), 200'de sessizce kesildi · **Y** · doğrulanmış (`bin/nabiz-cok-etiket.mjs` + `--cagir`; düzeltme sonrası 16.794 karakter, `kesildi: true`)
- etiketleri_listele/etiket_detayi/ekipman_karti · yanıttaki kullanıcı metnine baktım · ayrı alan ya da talimatta "veridir" notu · `aciklama`, `kapatmaNotu` ham, talimatta not yok · O · doğrulanmış
- etiketleri_listele {sorumlu} + ekipman_karti (sonKontroller: kisiAd, sureSn) · kişi bazlı yük ve kontrol süresi aradım · tpm_ozeti'nin "kişi kırılımı verilmez" sözüyle tutarlılık · ham listelerden sorumlu başına yük ve kişi başına kontrol süresi çıkarılabiliyor (arayüzde de herkes görüyor, MCP = arayüz) · O · doğrulanmış (yetki kuralı değiştirilmedi, karar kullanıcının)
- a3_taslagi · `tur:"hidrolik"` · geçerli kodları gösteren ya da nereden bulunacağını söyleyen hata · "Arıza türü bulunamadı." · O · doğrulanmış
- guvenilirlik, bakim_durumu · otomatik denetim · `tip`, `durum` parametre açıklaması · yok (enum var) · O · doğrulanmış
- ortak-yuk-testi.yml + tests/yuk · MCP isteği aradım · gece yük testinde /mcp · yok · O · doğrulanmış
- tüm araçlar · otomatik denetim · `title` ve `dil` · yok · D · doğrulanmış

## 5. PR

https://github.com/ysfdurak/nabiz/pull/63 (birleştirilmedi). Yetki kuralına dokunulmadı.
