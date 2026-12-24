# Depo rolleri: tek kaynak

Bu tablonun hazır kodu: [`sablonlar/ortak-cati/rol-yetki.mjs`](../sablonlar/ortak-cati/README.md). Projelere proje proje konuşularak takılır.

Çok kullanıcılı projelerde rol adları ve "kim neyi yapar" bu tabloya göre kurulur. Kaynak: kullanıcının saha anlatımı,
19 Aralık 2026. Ortak demo evreni (`sablonlar/evren`) aynı hiyerarşiyi taşır.

## Üç ayrı hat

| Hat | Basamaklar (aşağıdan yukarı) | Not |
|---|---|---|
| Operasyon | Personel, operatör → **Takım lideri** → **Operasyon yöneticisi** (bölüm, beyaz yaka) → Operasyon müdürü → Direktör | Takım lideri bölümünün personeliyle birlikte vardiyaya gelir: takım = bölüm + vardiya. |
| Teknik bakım | Teknisyen → Takım lideri → **Mühendislik yöneticisi** → Bakım müdürü | Gece ekip küçüktür; vardiyadaki teknisyen çağrıyla gider. |
| İdari | **Vardiya amiri** → İdari işler yöneticisi → İdari işler müdürü → Direktör | Vardiya amiri idari işlere bakar; operasyonun ya da bakımın ilk yöneticisi **değildir**. |

İSG uzmanı ve kalite uzmanı müdüre bağlı uzmanlardır.

## Uygulamalardaki karşılığı

| Proje | İş | Kim | Koddaki rol anahtarı |
|---|---|---|---|
| Kalkan | DÖF'ü açar | İSG uzmanı | `uzman` |
| Kalkan | DÖF'ü yürütür (yalnız kendine atanan) | Operasyon yöneticisi | `amir` (geriye uyum; ekranda "Operasyon yöneticisi") |
| Nabız, Arıza Defteri | Kırmızı etikete sorumlu atar, kapanışı onaylar, tanımları yönetir | Mühendislik yöneticisi | `sef` (geriye uyum; ekranda "Mühendislik yöneticisi") |
| Nabız | Gece kırmızı etiketi üstlenir | Vardiyadaki teknisyen (çağrıyla) | `teknisyen` |
| Zimmet | El terminali, telsiz, forklift anahtarı takibi; kayıp kararı, PIN kilidi | Takım lideri (karar 25 Aralık 2026; kodda hâlâ "Vardiya amiri") | `amir` |
| Zimmet | Kullanım dışı aracı yeniden kullanıma açar | İSG uzmanı (karar 25 Aralık 2026; Kalkan'da da böyle) | `isg` |

## Kural

- Yeni bir çok kullanıcılı projede roller bu tablodan seçilir. "Vardiya amiri" yalnız idari işler (ör. zimmet, giriş-çıkış) için kullanılır.
- Kişiyi değerlendiren ekranları (kişi bazlı ölçü, risk haritası) yönetici ve kendi ekibi için takım lideri görür.
- Rol anahtarı değişmez (kurum veritabanı, OIDC eşlemesi), yalnız ekrandaki ad ve demo kişileri değişir. Rol adı değişince aynı PR'da ekran testleri, yük senaryosu ve İngilizce katalog güncellenir.
