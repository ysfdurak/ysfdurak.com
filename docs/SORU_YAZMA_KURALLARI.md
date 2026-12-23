# Soru yazma kuralları

Soru, senaryo, vaka ya da test içeren her işte **ilk sorudan önce** okunur; yapay zekâya soru ürettirirken de istemin içine konur. Kuralların her biri Aralık 2026'da gerçek bir bankada bulunan bir kusurdan çıktı. Ölçüm araçları: `sablonlar/soru-denetimi/`.

**Amaç:** Konuyu bilmeyen biri şıklara bakarak doğruyu bulamasın, bilen biri de tuzağa düşmesin. Dört şıkta şans %25'tir; kör çözücü %30 dolayında kalmalı.

## Yazma sırası

1. Ölçülecek tek bilgiyi yaz. "Hangisi doğrudur?" bir bilgi değildir.
2. Doğru cevabı kısa yaz; gerekçesini açıklamaya bırak.
3. Konuyu yarım bilen birinin düşeceği üç yanılgıyı yaz. Metne dayalı soruda üçünü de **metnin kendi ayrıntısından** seç.
4. Dört şıkkı aynı kalıba ve yakın boya getir.
5. "Bu da doğru sayılır mı?" diye üç yanlışı tek tek oku.
6. Açıklamayı en son yaz: doğru neden doğru, en çekici yanlış neden yanlış.

## Yanlış şık

- **Gerçek bir yanılgıdır.** "Hiçbiri", "Yavaştır", "Depoyu sil" gibi boş şık yazılmaz.
- **Metin sorusunda metinden gelir.** Metinde geçen ama bu sorunun cevabı olmayan bilgi kullanılır.
  - Kötü: "Borular neden değiştirilmeli?" → *çok gürültülü · çok soğuk · çok pahalı*. Metni okumayan üçünü de eler.
  - İyi: → *usta martta indirim yapıyor · duvar zaten açılacak · yeni lavabo eski boruya uymuyor*. Hepsi metindeki sözcükler.
- **Dolgu sözcükten kurulmaz:** "çok …, yeni bir …, para, arkadaş, dükkân" (*too…, new, money, friend, shop*). Bu sözcükler bankada yalnız yanlışlarda toplanınca imza olur.
- **Kesinlik sözcüğü yalnız yanlışta durmaz:** her zaman, yalnızca, tamamen, asla.
- **Doğruyla aynı türdendir.** Komut sorusunda dört komut, kavram sorusunda dört kavram; gün sorusunda dört gün.
- **Biri öbürünü kapsamaz** ("otelde" / "liman yakınındaki otelde"); ikisi birden elenir.
- **Aynı yanlış şık çok soruda dolaşmaz**; bir ifade en çok sekiz soruda.

## Doğru şık

- Soruların şans kadarında en uzun, şans kadarında en kısa olur.
- Gerekçe, "ya da", noktalı virgül ve ek ayrıntı taşımaz.
- Yeri karışıktır; C, B, A diye düzenli dönmez. Açıklama şıkkı harfiyle anmaz.
- Senaryoda hep aynı davranış değildir. Doğru cevap sürekli "sorarım" ise bilgi sahneye verilir, karar sorulur.
- Tektir. Çeldirici inandırıcı oldukça ikinci doğruya dönüşebilir.

## Sayılı, kodlu ve kalıp soruları

- Yanlışlar doğrunun tek parçası değiştirilerek üretilmez. 48 16 / 49 16 / 48 17 / 50 16 dizisinde en çok tekrar eden sayıyı seçen doğruyu bulur.
- İki parça seçilir, şıklar **AB, A'B, AB', A'B'** olur. Dört ayrı fikir varsa yanlışlar da kendi aralarında eşlenir.
- Birleştirilen yanlış yeniden okunur: iki olumsuzluk birbirini götürüp doğruyu verebilir ("provided that they do not" = "unless they do").

## Dil

- Metin insan ağzındandır; kişiler kendi işinin diliyle konuşur. Aynı açılış, kapanış ve cümle kalıbı sayılır.
- Senaryodaki süre, fiyat ve sıra gerçek hayata uyar.
- Bir sorunun açıklaması ya da başka bir soru, cevabı ele vermez.

## Sayım ve düzeltme

- Her soruda dört şık vardır; sınav biçimi beş istiyorsa beş. İki ve üç şıklı soru ayrıca sayılır (`r.azSik` boş olmalı), çünkü çözücü iki şıklıyı ölçmez.
- Önce sayım yapılır: depodaki bütün soru dosyaları listelenir. Listede olmayan yeni banka testi kırmızı yapar. Ölçülen dosya, kullanıcının gördüğü dosyadır.
- Düzeltme kaynağa yazılır, üretilen dosya elle değiştirilmez; kopyalar (Word, Excel, statik sayfa) aynı işte yenilenir.
- Şık değişince açıklama da okunur. Eski şıkkı alıntılayan cümle yeniden yazılır; öğretilen kalıp şıkta kalır.
- Yanlıştan silinen sözcük doğruya yığılırsa yeni ipucu olur; her turdan sonra `imza.cjs` iki yönde çalıştırılır.
- Test kırmızıysa **sınır yükseltilmez, soru düzeltilir**.

## Yayından önce

| Bak | Araç | Sınır |
|---|---|---|
| Biçimden ve sözcükten tahmin | `kor-cozucu.cjs` → `r.kor` | hedef %30, en çok şans + 15 puan |
| En çok tekrar eden parçayı seçen | `r.ortak` | %35 |
| Doğru en uzun / en kısa | `r.enUzun`, `r.enKisa` | %30 |
| Dört şıktan az | `r.azSik` | 0 |
| Dolgu şıklı soru (metin soruları) | `imza.cjs` → `oran` | %1 |
| Gözle okuma | bankadan rastgele 25 soru | bilmeden çözülen, garip duran ya da iki doğrusu olan soru kalmaz |

Oran düşük diye soru iyi sayılmaz: çözücü anlamı görmez, son kararı gözle okuma verir. Tersi de geçerli: doğru cevabı aynı olan birkaç bilgi sorusu oranı yükseltir; okununca sağlamsa zorla bozulmaz.

## Yapay zekâya soru ürettirirken isteme eklenecek parça

```
Her soru tek bir bilgiyi ölçsün, dört şıkkı olsun. Şıklar aynı kalıpta ve yakın boyda olsun; doğru şık en uzun olmasın, gerekçe taşımasın.
Yanlışların her biri konuyu yarım bilen birinin düşeceği gerçek bir yanılgı olsun. Metne dayalı soruda yanlışları metinde geçen ama bu sorunun cevabı olmayan ayrıntılardan yaz.
"Çok pahalı, çok uzun, yeni bir…, hiçbiri" gibi dolgu şık ve yalnız yanlışlarda "her zaman, yalnızca, asla" kullanma.
Yanlışları doğrunun tek sözcüğünü değiştirerek üretme; iki öğe seç, AB, A'B, AB', A'B' yaz.
Bitince her yanlış için "bu da doğru sayılır mı?" diye kontrol et ve doğrunun yerini karıştır.
```
