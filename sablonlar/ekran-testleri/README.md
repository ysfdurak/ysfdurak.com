# Ekran testleri

Birim testleri parçaları tek tek dener. Çok gözlü taramada (Aralık 2026) çıkan ciddi hatalar ise parçaların **arasındaydı**:
Emanet'te 225 test yeşilken eğitim planı izinli kişiye oturum yazıyor, İngilizcede ilk tepki süresi boş çıkıyordu.
Bu araç çalışan uygulamayı tarayıcıda açar ve on bir soruyu sorar:

| Bölüm | Soru | Emanet'te yakaladığı |
|---|---|---|
| `esit` | Aynı sayı bütün ekranlarda aynı mı? | kişi toplamı, genel toplamdan eksik |
| `dil` | Türkçe ve İngilizce ekranın sayıları eşit mi? | ilk tepki TR 11 dk, EN "-" |
| `gecersiz` | 0, eksi, boş, geçmiş/gelecek tarih sessizce değişiyor mu? | "0 gün" 21 gün hesaplandı |
| `taslak` | Yazılan metin yenileyince, dil değişince duruyor mu? | çağrı metni siliniyordu |
| `rastgele` | Rastgele iş yapılırken hep doğru olması gereken kurallar tutuyor mu? | izinli güne eğitim yazılıyordu |
| `duzen` | Her ekran telefonda (360) ve bilgisayarda, iki dilde düzgün mü? | İngilizcede adımlar tek sözcüklük sütuna sıkışıyordu |
| `bos` | Dokunulmamış form kaydediliyor mu, nedeni söyleniyor mu? | (kural; Duruş'ta boş Nordik anketi "şikâyet yok" sayılıyordu) |
| `dosya` | İndirilen Excel/CSV'de metin yazılmış sayı, `undefined`, `NaN` var mı? | (Duruş'un İngilizce Excel'inde var) |
| `iki_sekme` | Aynı tarayıcıda iki sekme açıkken birinin kaydettiğini öbürü siliyor mu? | (19 Aralık 2026: yedi projede son yazan sekme öbürünün ilerlemesini siliyordu) |
| `kayma` | Açılış telefonda, yavaş ağda düzen kaydırıyor mu (CLS ≤ 0,1), ilk büyük içerik geç mi geliyor (LCP ≤ 2500 ms)? | (20 Aralık 2026: Teşvik CLS 0,256, İvme LCP 4736 ms; ikisi de yalnız gece ölçümünde görüldü) |
| `turkce` | İngilizce kullanan biri herhangi bir yerde Türkçe görüyor mu: ekran, ipucu, seçenek, ileti, indirilen dosya? | (23 Aralık 2026: Bütçe Sapma'nın İngilizce raporunda örnek adlar ve ayar ekranı Türkçeydi) |

`duzen` her ekranda sekiz şeye bakar: açılışta görünen hata kutusu, taşan ya da kesilen yazı, fare tekerleğiyle değişen sayı alanı, yazısız ölçek değeri,
ekranda kalmış `null`/`undefined`/"[doğrulanacak…]", "fotoğraf çek/seç" düğmesinin yanlış yolu açması (ve yalnız kameraya izin veren alan), sayfanın sonunda sabit bir düğmenin
içeriği örtmesi. Bilerek yana kayan tablo, üç noktayla kısaltılan yazı ve kaybolan bildirim sayılmaz. `duzen_haric` taşma, tekerlek, örtme
ve (19 Aralık 2026'dan beri) ekranda kalmış artık için geçerlidir: veri aracının SQL `NULL`'u gösteren önizlemesi gibi bilerek gösterilen değer
o alanla dışarıda bırakılır. İçerikte konu adı olarak geçen sözcük (Python dersinde pandas `NaN`) `"artik_izin": ["NaN"]` ile gerekçesiyle izinlidir.

**Hata kutusu (24 Aralık 2026):** ekran açılır açılmaz (ayardaki adımlardan sonra, test başka bir şeye dokunmadan) hata kutusu görünüyorsa bulgudur.
Kutu: yazısı görünen `role="alert"`, adı `hata`/`error` ile biten sınıf ya da kimlik (`form-hata`, `error-banner`), `.alert.danger`; ayrıca hangi öğede
olursa olsun tarayıcının hata cümlesi (`X is not defined`, `Failed to fetch`; kod örneği `pre`/`code` hariç). Gizli ve boş kutu sayılmaz. Arıza Defteri'nin
Tanımlar ekranı "OrtakMetin is not defined" kutusuyla boş açılırken bu bölüm 0 bulgu veriyordu.
Adımları bilerek hata gösteren ekran ya da hatayı örnek olarak anlatan içerik `"hata_haric": "#seçici"` ile (genel ya da ekran bazında) gerekçesiyle dışarıda kalır.
Bağlı servisi olmayan yerel koşuda "servise ulaşılamadı" kutusu da bulgudur: CI'da o servis ayağa kaldırılır.
Kural **boş ekranı** tek başına bulmaz (hata hiç yazılmadıysa kutu da yoktur): listesi olan ekranda satır sayısını `esit` ile API'ye karşı denetleyin.

**Uzun sözcük (19 Aralık 2026):** telefon genişliğinde her görünen yazı alanına boşluksuz 600 harf yazılır (gönderilmez); alanın
canlı önizlemesi, arama sonucu ya da ileti sayfayı taşırır ya da kutusunda keserse "uzun sözcük taşması" bulgusu çıkar. Kayıttan
sonra başka ekranda görünen metin hoyrat `yazi` bölümünde denenir. Ekran bazında kapatmak: `{"sayfa": "#x", "uzun": false}` (gerekçeyle).

**Sınavı (Aralık 2026):** Duruş'un 15 Aralık sürümünde koşturuldu. Kullanıcının gördüğü taşan ekranların, tekerlekle değişen
alanların, yazısız ölçeklerin, galeriye izin vermeyen fotoğraf alanının ve Excel'deki metin sayıların hepsini buldu.
Düzeltilmiş sürümde iki yeni sorun çıkardı. Bulamadıkları yargı konuları: yöntemin işe uymaması, gereksiz alan,
anlaşılmayan çizim. Onlar için `araclar/inceleme/README.md` › Katmanlar.

## Açılış: kayma ve LCP (`kayma`)

Ayardaki açılış adresini (`adres` + `yol` + dil eki + `sayfa`) telefonda 412×823 (dokunmatik) her dilde ve masaüstünde 1280×900
açar; ağ 150 ms gecikme, 1,6 Mbit/s indirme, ~96 KB/s yükleme, işlemci 4× yavaş. Kullanıcı girdisiyle gelmeyen kaymaların toplamı (CLS) ve
son LCP zamanı ölçülür; `bekle` seçicisi görünene kadar (yoksa sayfa yüklenene kadar) beklenir, sonra 1,5 sn daha dinlenir. `hazirla`
koşmaz: ölçülen ilk açılıştır. Aşımda en büyük kaymanın kaynak öğeleri (`footer.alt y 227→558`) ve LCP öğesi yazılır; her ölçüm
yeşilken de `KAYMA` satırıyla basılır (sınıra yakınlık görünsün). LCP sınırı yalnız telefonda uygulanır.

```json
"kayma": {"bekle": "#sonuc .kpi", "cls": 0.15, "lcp": 3000, "gerekce": "harita kutusu boyunu sunucudan alıyor; düzeltme #123"}
```

- **Gece ölçümüyle ilişkisi:** `istemci-performans.yml` aynı açılışı her gece Lighthouse'la ölçer (bütçe CLS ≤ 0,25, LCP ≤ 4000 ms);
  bu bölüm onun PR'daki ön kapısıdır, yerel yavaşlatma Lighthouse'tan hafif olduğu için sınırları bütçenin altında tutar.
- **Geçiş kuralı:** `kayma` ayarı **yoksa bölüm varsayılan sınırlarla koşar** (öteki bölümlerdeki "boş bölüm ayar hatasıdır" kuralı
  burada yok). Bilerek seçildi: ayar gerekmeden her kopya ölçer, gece bütçesini aşacak site şablon kopyalandığı PR'da kırmızı olur.
  Ayar yalnız `bekle` seçicisini (veri ya da ilk sonuç geç çiziliyorsa; yoksa ölçüm erken biter) ve gerekirse sınırları verir.
- **Gevşek sınır gerekçe ister:** `cls` > 0,1 ya da `lcp` > 2500 `gerekce` olmadan verilirse bölüm `[kayma] ayar` bulgusuyla kırmızıdır.
- Uygulanamayan proje (açılışı giriş gerektiren, tarayıcı arayüzü olmayan) `"yok": {"kayma": "gerekçe"}` yazar.
- **Geri bildirim düğmesi:** ortak düğme (`geri-bildirim.js`, `olcum.js`) üst çubuğa yer tutucusuz giriyorsa bulgudur: açılıştan sonra
  yerini arayıp çubuğa girer ve yanındakileri kaydırır (20 Aralık 2026: Zimmet, Emanet, Termin). Çubuğa `<span data-geri-bildirim-yer></span>`
  koyun, CSS'te 40×40 yer ayırın; düğme simge olarak oraya girer. Yer tutucu o genişlikte gizliyse de bulgudur (düğme hiç çıkmaz).
- Başka açılış sayfası ya da birden çok sayfa: `"kayma": [{"ad": "Pano", "sayfa": "#pano", "bekle": ".kart"}, …]`. Diller `"diller": ["tr"]`,
  dışarı giden istek `"engelle": ["**/harita.example/**"]` (varsayılan: ortak ölçüm servisi).
- Düzeltme yolu: yeri geç dolan alana baştan yer ayır (`min-height`, iskelet), ilk ekranın metnini HTML'e koy (betik ve API yanıtını beklemesin).
- **Sınavı:** `test_ekran_testleri.py` › `Kayma`: geç dolan, yeri ayrılmamış alanı olan sayfada CLS ve LCP kırmızı, kayan öğe ve LCP öğesi
  yazılır; yer ayrılmış sayfada yeşil. Teşvik'in düzeltmeden önceki sürümünde CLS 0,205/0,253 buldu, düzeltilmiş sürümde 0,03'ün altında.

## İngilizcede kalan Türkçe (`turkce`)

`duzen` listesindeki her ekranı ve `dosya` listesindeki her indirmeyi İngilizce açar; Türkçe harf, sık geçen Türkçe sözcük ya da katalogda
(`window.I18N_EN`) yalnız Türkçe tarafta geçen sözcük arar. Excel'de sayfa adı, hücre, formül içindeki metin, not, grafik ve sayı biçimi de okunur.
Ayarsız koşar; İngilizce sürümü olmayan proje `"yok": {"turkce": "neden"}` yazar.

```json
"turkce": {"izin": ["Şişli", "/[A-ZÇĞİÖŞÜ][a-zçğıöşü]+ [A-ZÇĞİÖŞÜ]\\./"], "haric": "#yuklenen-veri", "gerekce": "semt adı özel addır"}
```

- Kullanıcının yazdığı ya da yüklediği metin çevrilmez: öğede `translate="no"` ya da ayarda `haric`. Örnek veri ise çevrilir: İngilizce deneyen biri
  örneği de anlamalı.
- `"evren": "../../src/evren/evren.json"` (ayar dosyasına göre): ortak demo evrenindeki mağaza, şehir ve tedarikçi adları özel ad sayılır. Kişi adı sayılmaz: İngilizce ekranda Türkçe kişi adı ("Kaan Aydemir") bulgudur, `ad_en` görünmelidir (`sablonlar/evren/adlar-en.mjs`, `adlar_en.py`).
- İngilizce demo ayrı derleme ve ayrı örnek veriyse (İvme, `ivme-en`): `"ayri_kosu": "neden"`. Genel koşu atlar ve bunu yazar; iş akışı İngilizce derlemede
  `--yalniz turkce` ile koşar.
- Tarayıcı dışındaki sürüm (Excel eklentisi, makro, masaüstü) kendi testinde aynı soruyu sorar: `turkce_mi` ve `dosya_metinleri` içe aktarılır.
- Bu test makinenin görebildiğini görür. Yayından önce bir kişi de baştan sona dener: `docs/KONTROL_LISTESI.md` madde 34.

## Hoyrat kullanıcı (`hoyrat.py`)

Aynı ekran listesini (`duzen`) kullanır, ayrıca ayar istemez. Her ekranda absürt şeyler yapar:

| Bölüm | Ne yapar | Kırmızı sayılan |
|---|---|---|
| `yazi` | her alana 20.000 harf, boşluksuz 600 harf, emoji, HTML, `1e308`, 0001 yılı; sonra bütün düğmeler | taşan ekran, kutusunda kesilen uzun sözcük, çalışan HTML, 5xx, söylenmeyen ret |
| `dosya` | alanın türüne göre: 60 görsel birden, 45 MB, boş, uzantısı yalan, 200 harfli ad; 200.000 satır ve bozuk CSV, Türkçe Excel (Windows-1254) CSV'si, yarım Excel, bozuk JSON, bozuk video | sessizce yutulan dosya, çöken sekme, bozulan Türkçe harf, kabul edilen sahte görsel |
| `seri` | makul doldurulmuş formda her düğmeye art arda 10 kez | tek iş için birden çok kayıt |
| `sekme` | aynı iş 4 sekmede aynı anda | 5xx, sayfa hatası, donma |
| `maymun` | tohumlu rastgele: tıkla, yaz, geri, yenile, döndür, bağlantıyı kes | sayfa hatası, boş ekran, `undefined` |

- **Dosya alanı düğmenin arkasındaysa** ayara yazılır, test gerçek kullanıcı yolundan gider:
  `"hoyrat": {"dosya": [{"ad": "Yedek", "sayfa": "#kayit", "adimlar": [], "sec": "#dosya-sec", "kabul": "json", "gonder": "#yukle"}]}`. İlk koşuda
  `--ayrinti` ile her dosyaya verilen cevap gözle okunur: yanlış ekranda koşan test de "0 bulgu" yazar.
- `"hoyrat": {"ortak_oturum": false}`: ayarda ortak oturum açıksa bile her ekran kendi deneme alanını açar (rastgele bölüm ortak kayıtları silip sonraki
  ekranı açılmaz hâle getirebilir). `artik_izin` hoyratta da geçerlidir.
- **Ekran gerçekten açıldı mı:** rastgele bölümün başında, yalnız adresle açılan iki ekran aynı yazıyı gösteriyorsa "ekran açılmadı" bulgusu yazılır.
  Açık pencere varken düğmeler pencereden, `<main>` olmayan sayfada bütün sayfadan alınır.
- Yalnız yerel adreste koşar; canlı siteye binlerce kayıt göndermez. Ayrıca bir yük testi değildir (k6 ayrı).
- Yavaştır (Kalkan'da 15 ekran, dört bölüm paralel yaklaşık 8 dakika): PR'da değil, haftalık ve elle koşar (örnek: Kalkan `.github/workflows/hoyrat.yml`).
- Demoda dosya alanı olmayan projede `dosya` bölümü kurum kipinde, ayrı ayarla koşar (Kalkan `hoyrat-kurum.json`).
- Özet satırında "kabul edilen istek" 0 ise test yalnız hata iletilerini denemiştir; formu geçerli dolduran adım eklenir.
- **Sınavı:** `test_hoyrat.py` bilerek bozulmuş sayfada sekiz hata türünü bulur, düzgün sayfada susar. Kalkan'da 17 Aralık 2026'da 3 hata buldu.

## Projeye ekleme

1. `ekran_testleri.py` dosyasını projede `tests/ekran/` altına kopyala (kopya değiştirilmez; `tara.py` farkı bulur).
2. `tests/ekran/ekran.json` yaz (aşağıda). Uygulanamayan bölüm `"yok": {"dil": "İngilizcesi yok"}` ile gerekçesiyle kapatılır;
   boş bırakılan bölüm hata sayılır. Tek ayrık: `kayma` ayarsız da varsayılan sınırlarla koşar; ilk gerçek içerik betikle ya da
   API'den geliyorsa `"kayma": {"bekle": "<o içeriğin seçicisi>"}` eklenir. Projenin elle yazılmış `kayma_testi.py`'si varsa
   ölçüm kısmı bu bölüme geçer; projeye özgü ek denetimleri (betiksiz giriş ekranı, HTML'deki hazır metin) kendi testinde kalır.
3. CI'da uygulamayı başlat ve `python3 tests/ekran/ekran_testleri.py --adres … --ayar tests/ekran/ekran.json` koştur.
4. Kuralı yazınca **bir kez bozuk sürümde dene**: kırmızı olmuyorsa kural bir şey denetlemiyordur.

## Ayar

```json
{
  "diller": {"tr": "?lang=tr", "en": "?lang=en"}, "dil_dugmesi": "#dil", "gorunum": [390, 844],
  "hazirla": [{"tikla": "text=Örnek veriyle dene"}],
  "esit": [{"ad": "Açık iş", "kaynaklar": [{"sayfa": "#ozet", "desen": "Açık iş (\\d+)"}, {"sayfa": "#liste", "js": "() => document.querySelectorAll('.is').length"}]}],
  "dil": ["#ozet", {"sayfa": "#rapor", "adimlar": [{"ac_hepsi": 1}], "yoksay": ["v\\d+\\.\\d+"], "izin": 0}],
  "gecersiz": [{"ad": "Gün", "sayfa": "#plan", "alan": "#gun", "degerler": ["0", "-1", ""], "gonder": "#hesapla"}],
  "taslak": [{"ad": "Not", "sayfa": "#not", "alan": "#metin", "deger": "deneme", "olaylar": ["yenile", "dil"]}],
  "duzen": ["#ozet", {"sayfa": "#form", "adimlar": [{"ac_hepsi": 1}]}], "duzen_haric": "", "olcek_haric": "#adet",
  "bos": [{"ad": "Kayıt", "sayfa": "#yeni", "gonder": "#kaydet", "degismez": "() => localStorage.length"}],
  "dosya": [{"ad": "Rapor", "sayfa": "#ozet", "indir": "#excel", "metin_kalsin": ["^47\\d+$"]}],
  "iki_sekme": [{"ad": "İlerleme", "sayfa": "#ders", "a": [{"tikla": "#coz-1"}], "b": [{"tikla": "#coz-2"}],
    "kontrol": "() => { const c = JSON.parse(localStorage.getItem('ilerleme')).cozulen; return c.includes(1) && c.includes(2) || 'kayıtta ' + c }"}],
  "kayma": {"bekle": "#ozet .kpi"},
  "rastgele": [{"ad": "İş akışı", "adet": 25,
    "eylemler": [{"ad": "iş aç", "agirlik": 3, "js": "async () => { /* window.__r(n): tohumlu 0..n-1 */ }"}],
    "kurallar": [{"ad": "toplam tutar", "js": "async () => true || 'neden'"}]}]
}
```

Adımlar: `tikla`, `yaz: [seçici, değer]`, `sec: [seçici, değer]`, `isaretle`, `git: "#ekran"`, `js`, `ac_hepsi`, `bekle: ms`.

- **`iki_sekme`:** iki sekme aynı anda açılır (ikincisi eski hâli gösterir); A sekmesi `a` adımlarını, ardından B sekmesi `b` adımlarını
  yapar; üçüncü, yeni açılan sekmede `kontrol` ikisinin de kaydını görmeli (`true` ya da nedeni). Veriyi yalnız sunucuda tutan uygulama
  `"yok": {"iki_sekme": "veri sunucuda, her kayıt tek iş"}` yazar. Sınavı: `test_iki_sekme.py`.
- **Ekran gerçekten açıldı mı:** giriş ya da deneme alanı isteyen uygulamada `hazirla`, beklenen öğe yoksa `throw new Error(...)` ile durur.
  Aralık 2026: Zimmet'te saatlik alan sınırı dolunca dört ekran yerine karşılama sayfası denetlendi ve "0 bulgu" yazdı.
- **Sayfa hatası her bölümde:** denetimlerin açtığı her sayfada yakalanmamış JS hatası (pageerror) `[sayfa-hatasi]` bulgusudur.
  Bilinen ve kabul edilen hata `"sayfa_hatasi_yoksay": ["düzenli ifade"]` ile geçilir. 25 Aralık 2026: Kıvılcım'da açılış günün
  karışımı Sözel alana denk geldiği günlerde hata veriyordu; araç sayfayı on bir denetimde açtığı hâlde hatayı dinlemiyordu.
  Tarihe ya da rastgeleliğe bağlı ekranı olan proje kendi testinde açılışı birden çok günle de dener (Kıvılcım `tests/konsol_test.py`).
- **`"ortak_oturum": true`:** yalnız bakan bölümler (`duzen`, `dil`) tek deneme alanını paylaşır; sınır dolmaz, koşu kısalır.
- **Uyarı nasıl anlaşılır:** tarayıcının balonu, `aria-invalid` ya da ekrana yeni gelen uyarı cümlesi. Yalnız `min="1"` yetmez.
- **Kaybetmek yerine sormak da olur:** `taslak`, çıkmadan önce onay soran uygulamayı geçerli sayar.
- **Rastgele bölümü tohumludur.** Bulgu, tohumu ve son altı işi yazar; `--tohum` ile aynen tekrarlanır. PR'da sabit tohum,
  gecede tarih ve daha çok adım (`--tohum $(date +%Y%m%d) --adet 200`).
- Kurallar sahadan gelir ("izinli kişiye iş yazılmaz", "hurdadaki cihaz uyarıya çıkmaz"). Taramada bulunan her ciddi hata
  için bir kural ya da denetim eklenir.

## Testi kim yazar

Yeni projede beklentileri kodu yazan değil, kodu görmeyen taze bir ajan "uygulama ne yapmalı" belgesinden çıkarır. Hesap yapan
dosyalarda ayda bir kod bilerek bozulur; hâlâ yeşil kalan test değiştirilir.
