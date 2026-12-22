# İşleyiş turu: İvme

Koddan çıkarıldı (22 Aralık 2026), **Yusuf henüz düzeltmedi**. Düzeltilen satırın sonuna "✔ Yusuf" ya da doğrusu yazılır. Rol adları `docs/ROLLER.md`. "yok" = kodda böyle bir kural bulunmadı. Kör testte onaylanan satırlar "✔ Yusuf 18 Ara" ile işaretli.

## Kim ne yapar

| İş | Sahibi (hat, rol) | Gece / izin / ayrılışta kim | Onaylayan; gecikirse kime çıkar | Kodda nerede |
|---|---|---|---|---|
| Öneri verme | Her çalışan; bilgisayarı olmayan için kendi ekibinden biri ✔ Yusuf 18 Ara | Ayrılırsa öneri sürer; ödülü İK'ya e-postayla gider | — | `create`, `canEnterFor` |
| Ön değerlendirme | Ön değerlendirici (bölüm atama tablosundan); hedef 3 gün | İzinde bekler ya da müdürüne geçer (kurum ayarı, varsayılan bekler) | Üçüncü yönlendirmede karar üst sorumluya geçer | `canEvaluate`, `MAX_FORWARDS` |
| Bölüm değerlendirmesi | Bölüm sorumlusu = süreç geliştirmeci ✔ Yusuf 18 Ara; hedef 5 gün | Aynı izin kuralı; pasife alınanın işi müdürüne | — | `operationOwner`, `releaseUser` |
| Aksiyon planlama ve uygulama | Bölüm sorumlusu planlar, aksiyon sorumlusu yapar; hedef 5 + 30 gün | Aynı | Yeniden açma neden ister ✔ Yusuf 18 Ara | `actions` |
| Kazancı girme | Değerlendiren süreç geliştirmeci ✔ Yusuf 18 Ara; hedef 7 gün | Aynı | Onun müdürü (operasyon müdürü) onaylar ✔ Yusuf 18 Ara; hedef 3 gün | `gain`, `gainApprove` |
| Puanlama | Puanlama sorumlusu; hedef 3 gün | Aynı izin kuralı | — | `score` |
| Ödül | İK, ödül sorumlusu | yok | — | `reward` |
| Acil iş güvenliği riski | Öneri sayılmaz, İSG'ye gider | — | İSG | `SAFETY` |
| Geciken öneri | Bekleyen kişiye hatırlatma | — | 5 günden fazla gecikince müdürüne (süre ayarlanır) | `notify.escalateAfterDays` |
| Tanımlar, kullanıcılar, geri alma | Sistem yöneticisi | yok | Gerekçe ve geçmiş | rol `admin` |

## Veri

| Veri | Nereden gelir | Kim güncel tutar | Kurumda başka sistemde var mı (çift giriş) |
|---|---|---|---|
| Kişi, departman, yönetici | Excel ya da Microsoft 365 | Sistem yöneticisi | **Çift giriş:** İK; yönetici değişince onay yanlış kişiye gider |
| İzin tarihleri | Elle | Kişi kendisi ya da sistem yöneticisi | **Çift giriş:** İK izin sistemi |
| Bölüm–sorumlu tablosu | Tanımlar | Sistem yöneticisi | — |
| Eski öneriler | Excel ile toplu aktarım | Sistem yöneticisi | Bir kez |

## Sayılar

| Ekrandaki sayı | Uygulamadaki tanım | Kurumdaki karşılığı | Fark varsa |
|---|---|---|---|
| Öneri sayısı | İptal, İSG'ye giden ve "öneri değil" diye reddedilen hariç | Çoğu yerde hepsi sayılır | Karşılaştırırken söylenmeli |
| Onaylı kazanç | İki onayı tamamlanmış, geçerli kazanç; ilk yıl, brüt | Finansın onayladığı | Finans onayı akışta **yok** |
| Geciken | Aşama hedef gününü geçen; takvim günü (iş günü seçilebilir) | ? | — |
| Ortalama puan | Puanlanan yoksa "—" ✔ Yusuf 18 Ara | — | — |

## Çok depo

Organizasyon ağacı (departman → müdürlük → direktörlük → genel müdürlük) ve lokasyon var; görünürlük müdürlüğe göre. İki depo tek kurulumda çalışır, bölüm sorumlusu tablosunda depo ayrımı bölüm adıyla yapılır.

## Açık sorular (Yusuf'a)

1. Puanlamayı kim yapıyor: süreç geliştirme müdürlüğü mü, bir kurul mu?
2. Büyük kazançta finansın onayı gerekir mi (ör. belli bir tutarın üstü)?
3. Gecikme 5 günde müdüre çıkıyor. Sahada doğru süre bu mu?
