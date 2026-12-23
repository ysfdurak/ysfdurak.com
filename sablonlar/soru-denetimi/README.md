# Soru denetimi

Konuyu bilmeyen birinin, yalnız şıkların uzunluğuna, noktalamasına ve sözcüklerine bakarak kaç soruyu bildiğini ölçer.

- `topla.cjs`: `topla([dosyalar])` içerik dosyalarındaki çoktan seçmeli soruları bulur.
- `kor-cozucu.cjs`: `olc(sorular)` oranı, `yaz(ad, sonuç)` tek satırlık özeti verir. Beş parçalı çapraz sınama kullanır; bağımlılığı yoktur.

Depoya `tests/soru/` altına kopyalanır; örnek çağrı `kesit-excel/tests/soru-denetimi.cjs`. Sınır bugünkü ölçümün biraz üstüne konur. Test kırmızıysa sınır yükseltilmez, çıktıdaki sorular düzeltilir.

Sonuç şansa ne kadar yakınsa soru o kadar bilgi ölçer. Doğru cevap kendi konusunun sözcüklerini taşıdığı için şansa tam inmesi beklenmez.

Oran birkaç karışımın ortalamasıdır: 400'den az soruda 11, daha çoğunda 3 kez. Tek karışım küçük bankada ±5 puan oynuyordu.

## Soru yazarken

Yeni bir projede soru, senaryo ya da test varsa bu kurallar ilk sorudan önce okunur.

1. **Yanlış şık gerçek bir yanılgıdır.** Konuyu yarım bilen biri onu seçebilmeli. "Hiçbiri", "Python silinmiş" gibi boş şık yazılmaz.
2. **Şıklar aynı kalıpta ve yakın boydadır.** Doğru şık açıklama, ikinci seçenek ("ya da") ya da noktalı virgülle gerekçe taşımaz; gerekçe açıklamaya yazılır.
3. **Ters ipucu bırakılmaz.** Doğru şık soruların şans kadarında en uzun, şans kadarında en kısa olur.
4. **Kesinlik sözcüğü yalnız yanlışta durmaz.** "her zaman, yalnızca, tamamen, hemen, hiçbir" yanlış şıkların imzası olmamalı.
5. **Doğru davranış hep aynı fiil değildir.** Senaryoda doğru cevap sürekli "sorarım" ya da "ölçerim" ise sahneye o bilgi verilir, karar sorulur.
6. **Tek doğru vardır.** Yanıltıcı şık inandırıcı oldukça ikinci doğruya dönüşebilir; her değişiklikten sonra "bu da doğru sayılır mı?" diye okunur.
7. **Doğru şıkkın yeri karışıktır**, açıklama şıkkı harfiyle anmaz.
8. **Metin insan ağzındandır.** Aynı açılış, kapanış ve cümle kalıbı sayılır; kişiler kendi işinin diliyle konuşur.
9. **Düzeltme kaynağa yazılır.** Üretilen dosya elle değiştirilmez; kopyaları (Word, Excel, statik sayfa) aynı işte yenilenir.

10. **Önce sayım yapılır.** Depodaki bütün soru dosyaları listelenir; ölçülen sayı içerikle karşılaştırılır. Ölçülen dosya, kullanıcının gördüğü dosyadır; listede olmayan yeni banka testi kırmızı yapar.

11. **Açıklama önce okunur.** Şık kısaltılırken açıklamanın tırnak içinde öğrettiği ifade şıkta kalır. Her turdan sonra ele veren kelimeler iki yönde listelenir; yanlıştan silinen kelime doğruya yığılırsa yeni ipucu olur. Hedef: çözücü şansın en çok 15 puan üstünde.

12. **Şıklar ikişerli karşıt düzende yazılır.** Doğru şıkkın iki öğesi seçilir (A ve B); yanlışlar A'B, AB' ve A'B' olur. Yalnız doğruya benzeyen tek bir çeldirici konursa bilmeyen kişi "birbirine benzeyen iki şıktan biri" diye oranı ikiye katlar. Dört ayrı fikir yazılacaksa yanlışlar da kendi aralarında eşlenir.
13. **Bileşik yanlış yeniden okunur.** İki olumsuzluk birbirini götürüp doğruyu verebilir: "provided that they do not…" ile "unless they do…" aynı anlamdadır. Birleştirilen her şık tek tek okunur.
14. **Üç şıklı bankanın tabanı %33'tür.** Oranı düşürmek için dördüncü makul şık eklenir. Yeni şık metinde başka yerde doğru sayılıyor mu diye metinle karşılaştırılır.
15. **Ekrandaki sıra ayrıca denetlenir.** Şıkları kaydırarak dizmek karıştırmak değildir: doğru cevap C, B, A diye dönebilir. Doğrunun yeri sayılır; aynı yerin art arda gelmesi ve düzenli tekrar aranır.
16. **Şık değişince açıklama da okunur.** Eski şıkkı, harfini ya da sırasını ("ikinci seçenek") anan cümle silinir veya yeniden yazılır.
17. **Sayılı ve kodlu yanlışlar tek parça değiştirilerek üretilmez.** 48 16 / 49 16 / 48 17 / 50 16 dizisinde en çok tekrar eden sayıları seçen, soruyu okumadan doğruyu bulur. İki parça seçilir, şıklar AB, A'B, AB', A'B' olur. Ölçüm: `r.ortak`.
18. **Her soruda dört şık vardır ve test bunu ayrıca sayar** (`r.azSik` boş olmalı). Çözücü iki şıklı soruyu ölçüme almaz; sayılmayan soru temiz görünür.
19. **Kısa ve boş yanlış yazılmaz.** Doğru şık bir cümleyken yanlışların "Yavaştır", "Şehirler", "Depoyu sil" olması ortalamalarda görünmez; her turda bankadan 25 soru okunur.

Yayından önce: kör çözücü CI'da koşar, ardından bankadan 10 soru elle çözülür.
