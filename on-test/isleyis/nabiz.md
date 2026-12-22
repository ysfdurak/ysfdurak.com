# İşleyiş turu: Nabız

Koddan çıkarıldı (22 Aralık 2026), **Yusuf henüz düzeltmedi**. Düzeltilen satırın sonuna "✔ Yusuf" ya da doğrusu yazılır. Rol adları `docs/ROLLER.md`. "yok" = kodda böyle bir kural bulunmadı.

## Kim ne yapar

| İş | Sahibi (hat, rol) | Gece / izin / ayrılışta kim | Onaylayan; gecikirse kime çıkar | Kodda nerede |
|---|---|---|---|---|
| Vardiya başı kontrol | Operasyon, operatör (teknisyen ve mühendislik yöneticisi de yapabilir) | Her vardiyanın operatörü | Yapılmazsa Özet'te "kontrol yok"; kişiye ya da takım liderine haber gitmez: **yok** | `yetkiliMi('kontrol')`, `kontrolUyumu` |
| Etiket açma | Herkes | Aynı | — | `etiket_ac` |
| Beyaz etiketi giderme | Açan operatör ya da teknisyen; hedef 7 gün | yok | Aşağıdaki onay satırı | `etiket_kapat` |
| Kırmızı etiketi üstlenme | Teknik bakım, teknisyen (yalnız kendine alır) | Gece vardiyadaki teknisyen, çağrıyla. Uygulama teknisyene haber **göndermez** | Hedef: emniyet aynı gün, duran ekipman ertesi gün, diğer kırmızı 3 gün | `atamaYetkisi`, `HEDEF_GUN` |
| Sorumlu atama, hedef değiştirme | Mühendislik yöneticisi (teknisyen yalnız kendi işinde) | İzindeyken **yok**, ikinci yönetici tanımlanırsa o | — | `atamaYetkisi` |
| Kapanışı onaylama ya da reddetme | Etiketi açan kişi ya da mühendislik yöneticisi | Gece kapanan iş açan kişi onaylamazsa sabaha kalır | Süre sınırı ve otomatik onay **yok** | `ASAMALAR: onay` |
| Arıza duruşunu bitirme | Teknisyen, mühendislik yöneticisi | Gece teknisyen | — | `durus_bitir` |
| Diğer duruşu bitirme (ayar, küçük duruş) | Ekipmanı yeniden çalıştıran operatör | Aynı | — | `durus_bitir` |
| Kontrol listesi tanımı | Mühendislik yöneticisi | yok | — | `tanim` |
| Geciken işleri izleme | Mühendislik yöneticisi: 07:30'dan sonra tek bildirim (ntfy) | İzindeyken bildirim yine aynı telefona gider | Üst kademeye çıkış **yok** | `server/bildirim.js` |

## Veri

| Veri | Nereden gelir | Kim güncel tutar | Kurumda başka sistemde var mı (çift giriş) |
|---|---|---|---|
| Ekipman, kişi, arıza türü | Arıza Defteri (en geç bir saatte) | Mühendislik yöneticisi, Arıza Defteri'nde | Kişi ve vardiya İK / puantajda da var: **çift giriş** |
| Kontrol listeleri | Nabız Tanımlar ekranı ya da CSV | Mühendislik yöneticisi | Zimmet'te aynı forklift için **ikinci bir vardiya başı kontrol listesi** var |
| Bakım takvimi | Arıza Defteri'nin bakım kaydı | Teknik bakım | Kurumun bakım programı varsa çift |
| İş adedi, planlı süre (OEE) | Arıza Defteri; demoda sentetik | — | Gerçekte WMS'ten gelmeli |

## Sayılar

| Ekrandaki sayı | Uygulamadaki tanım | Kurumdaki karşılığı | Fark varsa |
|---|---|---|---|
| Kontrol uyumu | Yapılan / (ekipman × başlamış vardiya) | ? | Çalışmayan ekipman da beklenir mi? Yusuf'a |
| OEE | Kullanılabilirlik × performans × kalite, süreler toplanıp bölünür | Depoda çoğu yerde ölçülmez | — |
| Hızlı kontrol | Madde başına 6 saniyenin altında biten kontrol | — | Eşik sahada doğrulanmadı |
| Gecikme | Hedef günü geçmiş açık etiket | ? | — |

## Çok depo

Tek depo: alan (`kum`) kurumda tek, "ana". Kişide ve ekipmanda depo alanı yok; ikinci depo ayrı kurulum ister.

## Açık sorular (Yusuf'a)

1. Gece kapanan kırmızı etiketin onayının sabaha kalması doğru mu?
2. Gece kırmızı etiket açılınca teknisyen nasıl haber alıyor (telsiz, telefon)? Uygulama bildirsin mi?
3. Kontrol yapılmadığında takım lideri görmeli mi? Uygulamada takım lideri rolü hiç yok.
4. Operatör forklifti alırken hem Zimmet'in hem Nabız'ın listesini dolduruyor. Tek liste mi olmalı?
