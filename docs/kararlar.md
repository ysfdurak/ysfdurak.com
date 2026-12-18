# Kararlar

Tarihli karar kaydı: kararın kendisi, gerekçesi, değerlendirilen seçenekler ve sonucu. Yeni kayıt en üste.

## 18 Aralık 2026: rehberler, arama motorları ve trafik

### Rehber örnekleri gerçek veriyle yazılır
- **Karar (kullanıcı):** Rehberlerdeki örnekler ölçülmüş gibi uydurulmuş değerlerle değil, kaynağı belli gerçek veriyle yazılır. Varsayım varsa "varsayım" diye işaretlenir.
- **Gerekçe:** Kaynaksız "ölçüldü" ifadesi okuyucuyu yanıltır, uzman okuyucuda güveni bozar ve arama motorlarının özgün/güvenilir içerik ölçütüne ters düşer.
- **Uygulama:** Gürültü rehberi NIOSH HHE 2021-0111-3391 verisiyle, 7 israf rehberi kullanıcının tekstil dikim hattı iş etüdüyle, titreşim rehberi NIOSH HHE 2012-0182 ve Motmans 2012 verisiyle yazıldı.
- **Koruma:** `scripts/iddialar.test.mjs` "Rehberde ölçüm iddiası kaynaklı ya da senaryo olarak işaretli" testi; hata defterinde "Rehber örneği ölçülmüş gibi yazılmıştı".

### Ana trafik kaynağı arama motorları; LinkedIn kullanılmaz
- **Karar (kullanıcı):** Siteye ziyaretçi arama motorlarından gelmeli. LinkedIn tanıtım kanalı olarak önerilmez.
- **Uygulama:** Google Search Console'da yeni ve yenilenen 11 sayfa için dizine ekleme istendi. Bing Webmaster Tools'a site Search Console'dan içe aktarıldı (18 Aralık). Yandex Webmaster ve Cloudflare Crawler Hints (IndexNow) kullanıcıda bekliyor.
- **İzleme:** 4 Ocak 2027 zamanlanmış görevi Search Console ve Bing Webmaster verisini birlikte değerlendirir.

### Rehberler iki ürüne yığılmasın; konu seçiminde sıralama şansı hesaba katılır
- **Durum:** 29 Türkçe rehberin 18'i Duruş ya da Video İş Etüdü'ne bağlanıyordu.
- **Karar (kullanıcı):** Rehberler başka ürünlere de yayılsın; yeni konu seçilirken o aramada kaçıncı sıraya çıkabileceğimiz düşünülsün.
- **Değerlendirilenler:** Monte Carlo proje süresi (rakip az, akademik), DAX CALCULATE (Türkçe içerik boşluğu), yetkinlik matrisi, kullanılmayan ölçüler (EN), RACI ve SQL JOIN (büyük sitelerin hâkim olduğu aramalar, ertelendi).
- **Uygulama:** Monte Carlo (TR/EN, Termin Olasılığı) ve DAX CALCULATE (TR, Kesit Power BI) rehberleri yayında; yeni "Proje Planlama ve Termin Riski" kümesi açıldı. Sonraki dalga (yetkinlik matrisi, kullanılmayan ölçüler) henüz karara bağlanmadı.

### Formlar tek sayfada; rehberler birbirine bağlı
- **Karar:** Rehberlerdeki indirilebilir formlar `/tr/formlar/` ve `/en/worksheets/` sayfalarında toplanır; her rehbere en az iki rehberden metin içi bağlantı gelir.
- **Gerekçe:** "ücretsiz form" aramaları için tek giriş sayfası; iç bağlantı yeni sayfaların taranmasını ve sıralamasını destekler.
- **Koruma:** `scripts/iddialar.test.mjs` "Her rehbere en az 2 rehberden metin içi bağlantı gelir" testi.
