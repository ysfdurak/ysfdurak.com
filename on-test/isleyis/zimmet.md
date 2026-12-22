# İşleyiş turu: Zimmet

Koddan çıkarıldı (22 Aralık 2026), **Yusuf henüz düzeltmedi**. Düzeltilen satırın sonuna "✔ Yusuf" ya da doğrusu yazılır. Rol adları `docs/ROLLER.md`. "yok" = kodda böyle bir kural bulunmadı. Bu projede "vardiya amiri" rolünün doğru sahip olup olmadığı **karar bekliyor** (`docs/ROLLER.md`).

## Kim ne yapar

| İş | Sahibi (hat, rol) | Gece / izin / ayrılışta kim | Onaylayan; gecikirse kime çıkar | Kodda nerede |
|---|---|---|---|---|
| Ekipman teslim alma (4 kapı) | Operasyon, çalışan; kiosk, sicil + PIN | Her vardiya aynı | Onayı sistem verir: ekipman uygun, belge, tek araç, kontrol listesi | `kurallar.teslimKapilari` |
| Sağlam iade | Üzerinde olan kişi | Amir kişi adına iade edebilir | — | `iade`, `adina_iade` |
| Hasarlı, eksik iade | Kişi; amir onun adına yaparsa not ve fotoğraf zorunlu | Aynı | Ekipman kendiliğinden kullanım dışı kalır | `iadeSonucu` |
| İade edilmeyen ekipman | İdari, vardiya amiri | O anki vardiyanın amiri | 12 saat sonra "kayıp şüphesi"; başkasına haber gitmez: **yok** | `AYARLAR.kayipSaat` |
| Kayıp kararı | Vardiya amiri, depo yöneticisi | Aynı | İkinci onay **yok**; not ve fotoğraf ister | `kayip_karar` |
| Kullanım dışını yeniden açma | Vardiya amiri, depo yöneticisi; hasarı bildiren kişi açamaz | Gece amiri de açabilir | Teknik bakımın onayı **yok** | `durum_degistir` |
| Dolap sayımı (kör) | Vardiya amiri | yok | Yapılmadığında uyarı: **yok** | `sayim` |
| PIN kilidini açma | Vardiya amiri, kendi vardiyası, kişi başına günde 2 | Başka vardiyayı yönetici açar | Üçüncüsünü depo yöneticisi | `pinKilidiAc` |
| Belge ve sağlık raporu girme | Depo yöneticisi | yok | — | `belge` |
| İşe dönüş eğitimi şartı | Depo yöneticisi | — | Şart kapanana kadar belge isteyen ekipman verilmez | `egitim_sarti` |
| Kalıcı zimmet (tablet), tutanak | Depo yöneticisi; amir yalnız görür | Ayrılışta iade hatırlatması: **yok** | Islak imza | `kalici` |

## Veri

| Veri | Nereden gelir | Kim güncel tutar | Kurumda başka sistemde var mı (çift giriş) |
|---|---|---|---|
| Kişi, sicil, vardiya | `tools/kullanici.js` | BT ya da depo yöneticisi | **Çift giriş:** İK. Vardiya sabit yazılır, haftalık değişen vardiya elle güncellenir |
| Belge bitiş tarihi | Elle | Depo yöneticisi | **Çift giriş:** İK / İSG eğitim takibi |
| Ekipman | `tools/ekipman.js` | BT | **Çift giriş:** Arıza Defteri, Kalkan, demirbaş |
| Periyodik kontrol raporu | Elle | Depo yöneticisi, amir | **Çift giriş:** Kalkan |

## Sayılar

| Ekrandaki sayı | Uygulamadaki tanım | Kurumdaki karşılığı | Fark varsa |
|---|---|---|---|
| Kayıp şüphesi | 12 saattir iade edilmemiş vardiyalık zimmet | ? | 4 saat fazla mesaide 12 saate denk gelir |
| Kapıda durdurulan | Son 24 saatte takılan teslim denemesi (10 dakikada bir sayılır) | Yok | — |
| Vardiya dışı | Kişi kendi vardiyası dışında almış | Fazla mesai | Yalnız işaret, engel yok |

## Çok depo

Tek depo: kişi ve ekipmanda depo alanı yok, vardiya saatleri sabit (08-16-24). İkinci depo ayrı kurulum ister.

## Açık sorular (Yusuf'a)

1. El terminali, telsiz ve forklift anahtarını kim takip eder: vardiya amiri mi, takım lideri mi?
2. Hasarlı forkliftin yeniden açılması teknik bakımın kararı mı? Bugün amir tek başına açıyor.
3. Kontrol listesinde maddelere tek tek bakılıyor mu, "hepsi evet" mi deniyor?
4. Kişilerin vardiyası haftalık dönüyor mu? Dönüyorsa "amir kendi vardiyasını görür" kuralı her hafta güncelleme ister.
5. Kayıp kararını tek kişi verebilir mi, depo yöneticisi de onaylamalı mı?
