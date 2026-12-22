# İşleyiş turu: Arıza Defteri

Koddan çıkarıldı (22 Aralık 2026), **Yusuf henüz düzeltmedi**. Düzeltilen satırın sonuna "✔ Yusuf" ya da doğrusu yazılır. Rol adları `docs/ROLLER.md`. "yok" = kodda böyle bir kural bulunmadı.

## Kim ne yapar

| İş | Sahibi (hat, rol) | Gece / izin / ayrılışta kim | Onaylayan; gecikirse kime çıkar | Kodda nerede |
|---|---|---|---|---|
| Arıza kaydı açma | İnsan değil, uygulama: Nabız (telefondan) ya da anahtarlı başka istemci | Gece de aynı | — | `POST /v1/arizalar` |
| Arıza kaydını kapatma | Kaydı açan istemci ya da yönetici anahtarı | Aynı | Uzun süre açık kalan kayıt panoda görünür, haber gitmez: **yok** | `arizaKapat` (`acan_degil`) |
| Yanlış kaydı düzeltme, iptal | Yönetici anahtarı (teknik bakım, mühendislik yöneticisi) | Anahtarı bilen | Eski ve yeni değer izde; silme yok | `YONETICI_ANAHTARLARI`, `ariza_iz` |
| Tanımlar (tip, ekipman, tür, kişi) | Mühendislik yöneticisi (tanım anahtarı) | yok | — | `TANIM_ANAHTARLARI` |
| Kişiyi ayrılmış yapma | Tanım anahtarı olan | Ayrılış gününden sonra bildiren ya da çözen olamaz | — | `ayrilis` |
| Panoya bakma | Mühendislik yöneticisi, depo müdürü, Süreç geliştirme | — | — | `web/app.js` |
| "Kim çözüyor" bölümü | Yönetici; kurumda varsayılan **kapalı** | — | — | `KIM_COZUYOR` |
| "Gördüm" işareti | Panoya bakan kişi, yalnız kendi tarayıcısında | Başkası görmez | — | tarayıcı kaydı |

## Veri

| Veri | Nereden gelir | Kim güncel tutar | Kurumda başka sistemde var mı (çift giriş) |
|---|---|---|---|
| Ekipman | Tanımlar ekranı ya da CSV | Mühendislik yöneticisi | **Çift giriş:** Zimmet ve Kalkan'da ayrı liste; demirbaş kaydı |
| Kişi, rol, vardiya | Tanımlar ekranı ya da CSV | Mühendislik yöneticisi | **Çift giriş:** İK / puantaj |
| Arıza türü ve kayıp sınıfı | Tanımlar ekranı | Mühendislik yöneticisi | Bakım programı |
| Planlı süre, üretim | Demoda sentetik; kurumda varsayım (vardiya başına 8 saat, ekranda yazar) | — | WMS |

## Sayılar

| Ekrandaki sayı | Uygulamadaki tanım | Kurumdaki karşılığı | Fark varsa |
|---|---|---|---|
| MTTR | Yalnız arızaların ortalama onarım süresi | Bakım programında çoğu zaman bildirimden kapanışa | Bekleme dahil mi? Yusuf'a |
| MTBF | (Planlı çalışma − planlı bakım − duruş) / arıza sayısı | Aynı (EN 13306) | Ayar ve küçük duruş sayılmaz |
| Kullanılabilirlik | Planlı süreyle ağırlıklı | ? | — |
| Tekrarlayan arıza | Türün sıklığından beklenenden fazla tekrar (son 30 gün) | Genelde "7 günde ikinci" | Yöntem ekranda yazar |

## Çok depo

Tek depo: tablolarda depo alanı yok. İkinci depo eklenince ekipman kodları çakışır (FL-01 iki yerde); önce ekipmana depo gerekir.

## Açık sorular (Yusuf'a)

1. Onarım süresi bildirimden mi, teknisyen başlayınca mı sayılıyor?
2. Kişi girişi yok, yetki anahtarla. Sahada "bu kaydı kim düzeltti" sorusu için yeterli mi?
3. Panoya her sabah kim bakıyor: mühendislik yöneticisi mi, bakım müdürü mü?
