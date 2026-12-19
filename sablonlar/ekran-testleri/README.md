# Ekran testleri

Birim testleri parçaları tek tek dener. Çok gözlü taramada (Aralık 2026) çıkan ciddi hatalar ise parçaların **arasındaydı**:
Emanet'te 225 test yeşilken eğitim planı izinli kişiye oturum yazıyor, İngilizcede ilk tepki süresi boş çıkıyordu.
Bu araç çalışan uygulamayı tarayıcıda açar ve dokuz soruyu sorar:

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

`duzen` her ekranda yedi şeye bakar: taşan ya da kesilen yazı, fare tekerleğiyle değişen sayı alanı, yazısız ölçek değeri,
ekranda kalmış `null`/`undefined`/"[doğrulanacak…]", "fotoğraf çek/seç" düğmesinin yanlış yolu açması (ve yalnız kameraya izin veren alan), sayfanın sonunda sabit bir düğmenin
içeriği örtmesi. Bilerek yana kayan tablo, üç noktayla kısaltılan yazı ve kaybolan bildirim sayılmaz. `duzen_haric` taşma, tekerlek, örtme
ve (19 Aralık 2026'dan beri) ekranda kalmış artık için geçerlidir: veri aracının SQL `NULL`'u gösteren önizlemesi gibi bilerek gösterilen değer
o alanla dışarıda bırakılır. İçerikte konu adı olarak geçen sözcük (Python dersinde pandas `NaN`) `"artik_izin": ["NaN"]` ile gerekçesiyle izinlidir.

**Uzun sözcük (19 Aralık 2026):** telefon genişliğinde her görünen yazı alanına boşluksuz 600 harf yazılır (gönderilmez); alanın
canlı önizlemesi, arama sonucu ya da ileti sayfayı taşırır ya da kutusunda keserse "uzun sözcük taşması" bulgusu çıkar. Kayıttan
sonra başka ekranda görünen metin hoyrat `yazi` bölümünde denenir. Ekran bazında kapatmak: `{"sayfa": "#x", "uzun": false}` (gerekçeyle).

**Sınavı (Aralık 2026):** Duruş'un 15 Aralık sürümünde koşturuldu. Kullanıcının gördüğü taşan ekranların, tekerlekle değişen
alanların, yazısız ölçeklerin, galeriye izin vermeyen fotoğraf alanının ve Excel'deki metin sayıların hepsini buldu.
Düzeltilmiş sürümde iki yeni sorun çıkardı. Bulamadıkları yargı konuları: yöntemin işe uymaması, gereksiz alan,
anlaşılmayan çizim. Onlar için `araclar/inceleme/README.md` › Katmanlar.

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
- Yalnız yerel adreste koşar; canlı siteye binlerce kayıt göndermez. Ayrıca bir yük testi değildir (k6 ayrı).
- Yavaştır (Kalkan'da 15 ekran, dört bölüm paralel yaklaşık 8 dakika): PR'da değil, haftalık ve elle koşar (örnek: Kalkan `.github/workflows/hoyrat.yml`).
- Demoda dosya alanı olmayan projede `dosya` bölümü kurum kipinde, ayrı ayarla koşar (Kalkan `hoyrat-kurum.json`).
- Özet satırında "kabul edilen istek" 0 ise test yalnız hata iletilerini denemiştir; formu geçerli dolduran adım eklenir.
- **Sınavı:** `test_hoyrat.py` bilerek bozulmuş sayfada sekiz hata türünü bulur, düzgün sayfada susar. Kalkan'da 17 Aralık 2026'da 3 hata buldu.

## Projeye ekleme

1. `ekran_testleri.py` dosyasını projede `tests/ekran/` altına kopyala (kopya değiştirilmez; `tara.py` farkı bulur).
2. `tests/ekran/ekran.json` yaz (aşağıda). Uygulanamayan bölüm `"yok": {"dil": "İngilizcesi yok"}` ile gerekçesiyle kapatılır;
   boş bırakılan bölüm hata sayılır.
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
