# İşleyiş turu: Kalkan

Koddan çıkarıldı (22 Aralık 2026), **Yusuf henüz düzeltmedi**. Düzeltilen satırın sonuna "✔ Yusuf" ya da doğrusu yazılır. Rol adları `docs/ROLLER.md`. "yok" = kodda böyle bir kural bulunmadı.

## Kim ne yapar

| İş | Sahibi (hat, rol) | Gece / izin / ayrılışta kim | Onaylayan; gecikirse kime çıkar | Kodda nerede |
|---|---|---|---|---|
| Ramak kala, tehlike bildirme | Herkes (adını vermeden de olur) | Fark etmez, QR her vardiyada açık | Onay yok; İSG uzmanının gelen kutusuna düşer. Bakılmayan bildirim başkasına çıkmaz: **yok** | `servis.bildirimEkle` |
| Saha turu bulgusu (5S dahil) | Operasyon yöneticisi, İSG uzmanı | yok | 5S bulgusunu operasyon yöneticisi "sonra" fotoğrafıyla kapatır, İSG bulgusunu uzman | `ROLLER.amir: bulgu` |
| Bildirimi riske bağlama | İSG uzmanı | Uzman izindeyse **yok** (ikinci uzman varsa o da yapabilir) | Onay yok | `sinifla` |
| Riski puanlama (Fine-Kinney) | İSG uzmanı | yok | Onay akışı yok; değerlendirme ekibinde kimlerin olduğu yazılır. Puan düşüşü kanıt ister | `puanla`, `kurallar.puanDegisikligi` |
| DÖF açma, sorumlusunu değiştirme | İSG uzmanı | Açık DÖF'ü olan sorumlu devredilmeden silinmez | — | `dof_ac`, `tools/kullanici.js --devret` |
| DÖF'ü yürütme | Bölümün operasyon yöneticisi (yalnız kendine atanan), İSG uzmanı | İzindeyken iş onda kalır; devri uzman yapar | İSG uzmanı onaylar (gönderen uzman kendi de kapatabilir). Termin geçince üst yöneticiye gitmez: **yok**, listede ve panoda gecikmiş görünür | `GECISLER` |
| 30. gün kalıcılık fotoğrafı | DÖF sorumlusu | yok | Eklenmezse: **yok** | `yenidenKontrolGun` |
| Periyodik kontrol sonucunu girme | Operasyon yöneticisi, İSG uzmanı (kontrolü yetkili servis ya da mühendis yapar) | yok | Uygunsuz çıkan ekipman, kontrolü yapan ve onarım notu yazılmadan uyguna dönmez | `kontrol_gir` |
| Eşik, ölçek, kurum listeleri | İSG uzmanı | yok | Gerekçe ve denetim kaydı | `ayar` |
| Pano ve denetim kaydına bakma | Depo müdürü, İSG uzmanı | — | — | `denetim` |

## Veri

| Veri | Nereden gelir | Kim güncel tutar | Kurumda başka sistemde var mı (çift giriş) |
|---|---|---|---|
| Kullanıcılar | `tools/kullanici.js` ya da kurum girişi (OIDC grubu) | BT | OIDC varsa tek kaynak; yoksa ikinci kez girilir |
| Bölge ve ekipman listesi | CSV / .xlsx | İSG uzmanı | **Çift giriş:** aynı forkliftler Zimmet ve Arıza Defteri'nde de ayrı durur |
| Periyodik kontrol tarihi | Elle | Operasyon yöneticisi, uzman | **Çift giriş:** Zimmet'te de "son rapor" ve kontrol tarihi var |
| Kaza kaydı | Yok (V2) | — | SGK bildirimi ayrı yapılır |

## Sayılar

| Ekrandaki sayı | Uygulamadaki tanım | Kurumdaki karşılığı | Fark varsa |
|---|---|---|---|
| Risk puanı | Olasılık × Frekans × Şiddet | Fine-Kinney | Etiketler kurum tablosuyla değişir |
| Eğilim uyarısı | 90 günde aynı riske ≥ 3 ramak kala | Kalkan'ın kendi eşiği | Ayarlar'dan değişir |
| Geciken DÖF | Termin günü geçmiş ve kapanmamış | ? | Yusuf'a |
| Tehlike sınıfı, RD geçerliliği | NACE → 2 / 4 / 6 yıl | RD yenileme tarihi | — |

## Çok depo

Tek depo varsayılır: `kurum_bolgeler` tek liste, kullanıcıda depo alanı yok. İkinci depo bugün ayrı kurulum demektir; ortak olması gereken: uzman, ölçek, müdür panosu.

## Açık sorular (Yusuf'a)

1. İSG uzmanı izindeyken gelen bildirime kim bakar? Bugün kimseye çıkmıyor.
2. Termini geçen DÖF depo müdürüne kendiliğinden gitmeli mi, panoda görünmesi yeter mi?
3. Periyodik kontrolde maddelere tek tek mi bakılıyor, "hepsi evet" mi deniyor (YOL_HARITASI 0c)?
4. Aynı forkliftin periyodik kontrolü hem Kalkan'a hem Zimmet'e giriliyor. Hangisi asıl kayıt olsun?
