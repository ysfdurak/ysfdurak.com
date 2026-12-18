# Mal kabul hikâyesi: çalışma notları (18 Aralık 2026)

Hikâyeyi kullanıcı, projelerin testleri bitince kendisi yazacak. Bu dosya o güne kadar alınan kararları,
Claude'un sahne taslaklarını ve denenen yöntemleri saklar. Hikâyenin önceki tam metni (sahne 1-7) 17 Aralık
sohbetinde ve Evren Kitabı'ndadır.

## Kullanıcının kararları
- Ölçümü (video çekimi ve analiz) **süreççi** yapar, takım lideri değil: tarafsız ölçüm, manipülasyon olmasın.
- **Kapasite araçtaki koli sayısından** çıkar. Araç ve model yalnız hazırlık (setup) demektir.
  **Model sayısı = işlenecek belge sayısı**; her model için ayrı şahit kontrolü yapılır.
- Hikâyede Zaman Etüdü ekranında ölçüm gösterilmesi istendi. Ekranın içi Flow'a çizdirilmez:
  gerçek ekran kaydı alınır, monitöre yaklaşan Flow çekiminden sonra kesmeyle eklenir.
- Blender denendi (aşağıdaki betik), bırakıldı: Flow'da akış (malzeme görselleri, başlangıç karesi, Extend,
  kurgu kuralları) düzgün yapılırsa kopukluk sorunu çözülür.
- Video biçimi için kullanıcının eğilimi: site için tek film, LinkedIn için çoklu kısa yapı (karar verilmedi).

## Claude'un önerileri (onaylanmadı)
- Süreççi olarak evrendeki Selin (Yalın Oyun mentoru).
- Yapı: site için 3-4 dk ana film + 30 sn fragman; LinkedIn için filmden kesilen 45-60 sn ders bölümleri
  ("Adamım az", "Herkes sekizde", "Model sayısını da al", "Kimseyi değil, işi ölçüyorum"); proje sayfalarında
  gerçek ekranlı tanıtım videosu ayrı kalır. Tüm araçlar tek filme sığdırılmaz; her hikâye 3-4 araç taşır.
- Açık soru: filmin tek cümlelik ana dersi ("ölçmeden karar verme" mi, "kök nedeni ara" mı).
- Mal Kabul Rezervasyon'a model sayısı alanı ve "koli süresi + model × model süresi + araç hazırlığı" kapasitesi.

### Sahne taslakları (6'nın devamı)
**6b. Kim ölçecek** — Planlamacı: "Abi senin söylediğin olmaz. Yarın biri az söyledi der, biri çok söyledi der.
Selin'i arayalım, ölçsün."

**6c. Rampa** — Selin telefonla boşaltmayı çeker. Ali: "Hızlı mı yapayım abla?" Selin: "Hiç değiştirme. Her gün
nasılsa öyle." Sinan: "Yavaş gösterirse ben yanarım." Selin: "Normal hızı ölçüyorum Sinan. Kimseyi değil, işi
ölçüyorum." (6c'nin Flow çekimi Zaman Etüdü'ne yüklenecek video olabilir.)

**6d. Ölçüm (ekran kaydı 10-15 sn)** — Selin: "Koli başına otuz saniye. Ama asıl fark başka yerde. Araçtaki her
model ayrı belge, ayrı şahit kontrolü demek. Model başına dört dakika." … "Tek modelli bin koli çabuk biter. Otuz
modelli iki yüz koli rampayı iki saatten fazla tutar." Planlamacı: "Ben listeye sadece plaka ve koli sayısı
alıyorum." Selin: "Model sayısını da al." … "Bu karışımla dokuz kişi saatte bin koli alır. On altı saatlik işi
bir saate yazmışsınız." Planlamacı listeye "Model" sütunu açar.

Varsayım (teyit bekliyor): model başına 4 dk, koli 30 sn/kişi, hitap ("abla" / "Selin Hanım"), süreççiyi kimin
çağırdığı, şahit kontrolünün içeriği, "ayrı belge"nin anlamı.

## Flow'da süreklilik yöntemi
1. Önce malzeme görselleri: Sinan, şoför, Selin portreleri; insansız mekânlar (kabul penceresi, avlu, rampalar).
2. Her çekimde ilgili malzemeler eklenir, istemde adıyla anılır; aynı ışık ve hava cümlesi birebir tekrarlanır.
3. Bağlanan çekimde önceki çekimin son karesi başlangıç karesi olur (Video > Frames); aynı aksiyon Extend ile sürer.
4. Kurgu: yön sabit (şoför solda, Sinan sağda), ses köprüsü (yağmur), hareketin ortasında kes.
5. Krediyi harcamadan önce tam çekim listesi.

## Blender betiği
`blender_set_kabul.py`: kabul ofisi ve penceresi, 6 rampa (4 kabul, 2 sevkiyat), tır sırası, koli yığınları,
4 kamera. Çalıştırma: `pip install bpy` (5.3) ve `python3 blender_set_kabul.py -- <çıktı klasörü>`
(ortam: `RX`, `RY`, `SAMPLES`, `ONLY=<kamera adı öneki>`). Figürler yalnız yerleşim içindir; görsel olarak
kullanılmaz. Ders: Blender `transform_apply` varsayılanı konum ve dönüşü de uygular; nesne kopyalanacaksa
`location=False, rotation=False` verilmeli.
