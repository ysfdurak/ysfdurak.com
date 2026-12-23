# Yıldız Ev & Yaşam: ortak demo evreni (evren kitabı)

Portföydeki iş uygulamalarının örnek verisi tek bir kurgusal şirkette geçer. Aynı kişi her uygulamada aynı unvanla,
aynı forklift aynı kodla, aynı olay aynı tarihte görünür: Arıza Defteri'nde duran FL-03'ün TPM kartı Nabız'da,
şarj alanındaki riski Kalkan'da, onunla ilgili öneri İvme'de, işi Pusula'da olur. Hepsi kurgudur.

- **Kaynak:** `uret.py` → `evren.json`, kitap `kitap.py` (`kitap_giris.md` + veri) (sürüm 1.1.0). Elle düzenlenmez; `uret.py` değişir, yeniden üretilir.
- **Projeye kopyalama:** `bash sablonlar/evren/esitle.sh <proje klasörü>` → `<proje>/evren/evren.json`. Kopya elle
  değişmez; haftalık güvenlik taramasındaki `kopya-sapma` kuralı ayrılan kopyayı bildirir.
- **Denetim:** `python3 araclar/demo-verisi/denetle.py --depolar <taze klonlar>`: evren kopyası yok, evren dışı kişi ya da
  ekipman kodu geçiyor mu. Kapsamdaki projeler `araclar/portfoy/envanter.json`'da `"evren": true`.
- **Kapsam:** iş uygulamaları (İvme, Pusula, Destek Merkezi, Emanet, Arıza Defteri, Nabız, Nabız Analiz, Kalkan, Zimmet,
  Termin Olasılığı, ShiftFlow, Bütçe Sapma, Duruş, Video Zaman Etüdü, Teşvik Laboratuvarı). Genel kitleye dönük araçlar ve
  Kesit serisi evrene bağlı değildir (kullanıcı kararı, 18.12.2026).

## Kurallar

1. Kişi, depo, ekipman, mağaza, tedarikçi ve kategori **evrenden** gelir; proje yalnız kendi kayıtlarını (arıza, öneri,
   çağrı, görev…) üretir. Evrende olmayan bir kişi gerekiyorsa önce `uret.py`'ye eklenir.
2. **Kodlar kalıcıdır.** Kod silinmez, adı değişmez; yerine yenisi eklenir (projelerdeki eski kayıtlar koda bağlıdır).
3. Rol etiketi (`rol`) projeler arası ortak sözlüktür; proje kendi yetki rolünü bundan türetir (ör. Kalkan'da
   `vardiya_amiri` → "amir"). Aynı kişi bir uygulamada şef, öbüründe amir olmaz.
4. İngilizce demo aynı yapıyı `ad_en` / `unvan_en` alanlarıyla kullanır; şirket adı İngilizcede *Yildiz Home & Living*. Kişi adları da İngilizcedir (mağaza, şehir ve tedarikçi adı aynı kalır).
   Kaydı Türkçe tutan sunuculu uygulama `adlar-en.mjs` ya da `adlar_en.py` kopyasını alır: ad yanıtta İngilizceye, istekte
   Türkçeye döner, yalnız demoda. Kurumda ad gerçek kişidir, çevrilmez.
5. Proje kayıtları **sahada mantıklı** olur: destek birimi işin içeriğinden gelir, tekrar yalnız bilerek ve işaretli olur,
   veride yapılan düzeltme üreticiye de yazılır (hata defteri, İvme demo verisi, 18.12.2026).

## Şirket

Yıldız Ev & Yaşam bir ev ve yaşam perakendecisidir: mobilya, ev tekstili, mutfak, banyo, aydınlatma, dekorasyon. Merkez İstanbul (Ataşehir ofis). 12 mağaza, 4 depo, 158 kişi.

| Kod | Depo | Şehir | Tür | Alan (m²) | Rampa kabul / sevk | Vardiya | Günlük koli kabul |
|---|---|---|---|---|---|---|---|
| GBZ | Gebze Ana Dağıtım Merkezi | Kocaeli | ana | 42.000 | 8 / 14 | 3 | 18.000 |
| TZL | Tuzla Aktarma Deposu | İstanbul | aktarma | 9.000 | 4 / 6 | 2 | 6.000 |
| ANK | Ankara Bölge Deposu | Ankara | bolge | 16.000 | 4 / 6 | 2 | 5.000 |
| IZM | İzmir Bölge Deposu | İzmir | bolge | 14.000 | 3 / 5 | 3 | 4.200 |

Üretim tesisi: **İnegöl Mobilya Fabrikası** (INF, Bursa), 26.000 m², 2 vardiya; şirketin kendi markalı mobilyasını üretir ve GBZ'yi besler. İvme'deki Üretim Müdürlüğü burasıdır.

Mal kabul **koli bazlıdır** (randevu kapasitesi koli ile planlanır). Gebze üç vardiya çalışır: 08–16, 16–24, 00–08.

## Organizasyon

- **Leyla Aksu**, Genel Müdür · MRK
  - **Zeynep Yıldırım**, Operasyon Direktörü · MRK
    - **Arda Özen**, Süreç Geliştirme Müdürü · MRK
      - **Gül Tuna**, Süreç Geliştirme Uzmanı (puanlama) · MRK
    - **Nihat Bozkurt**, Depo Müdürü (işveren vekili) · GBZ
      - **Elif Şahin**, İSG Uzmanı (B sınıfı) · GBZ · 1. vardiya
      - **Volkan Sezer**, İSG Uzmanı · GBZ · 2. vardiya
      - **Esra Keskin**, Kalite Uzmanı · GBZ · 1. vardiya
      - **İsmail Acar**, Kalite Uzmanı · GBZ · 3. vardiya
      - **Deniz Aydın**, İşyeri Hekimi (dış hizmet) · GBZ
      - **Ayşe Karaca**, İdari İşler Uzmanı · GBZ · 1. vardiya
      - **Mehmet Bulut**, İdari İşler Uzmanı · GBZ · 1. vardiya
      - **Sibel Yavuz**, İdari İşler Uzmanı · GBZ · 2. vardiya
      - **Nurcan Tan**, İdari İşler Uzmanı · GBZ · 3. vardiya
      - **Deniz Aktaş**, Süreç Geliştirme Uzmanı · GBZ · 1. vardiya
      - **Bora Köse**, Süreç Geliştirme Uzmanı · GBZ · 1. vardiya
      - **İrem Yaman**, Süreç Geliştirme Uzmanı · GBZ · 1. vardiya
      - **Gonca Baykal**, Lojistik Planlama Uzmanı · GBZ · 1. vardiya
      - **Ozan Kılınç**, Kapasite Planlama Uzmanı · GBZ · 1. vardiya
      - **Erkan Tunç**, Mal Kabul Yöneticisi · GBZ · 1. vardiya
        - **Cengiz Avcı**, Mal Kabul Takım Lideri · GBZ · 1. vardiya
          - Hüseyin Arı, Gülay Sevim, Okan Taş (depo personeli)
        - **Melek Çınar**, İade Sorumlusu · GBZ · 1. vardiya
          - Dilek Önal, Serdar Kurt, Buse Aksu (depo personeli)
      - **Sevgi Kara**, Stok ve Toplama Yöneticisi · GBZ · 1. vardiya
        - **Kerem Ateş**, Toplama Takım Lideri · GBZ · 1. vardiya
          - Sinan Uçar, Hatice Polat, Barış Ekinci, Kadir Özer, Ebru Yalçın, Taner Gök (toplama personeli)
        - Seda Kılıç, Rıza Uysal, Merve Çakır (depo personeli)
      - **Halil Ekinci**, Sevkiyat Yöneticisi · GBZ · 1. vardiya
        - **Mert Duru**, Sevkiyat Takım Lideri · GBZ · 2. vardiya
          - Cengiz Bal, Pelin Ateş, Mert Kaplan (depo personeli)
        - **Şule Tekin**, Paketleme Takım Lideri · GBZ · 1. vardiya
          - Aslı Duman, Volkan Er, Nihan Sarı (depo personeli)
      - **Ayşe Koç**, Vardiya Amiri · GBZ · 1. vardiya
        - Ali Yılmaz, Mehmet Kurt, Fatma Doğan, Kemal Aksoy, Zeynep Polat (forklift ve hat operatörü)
      - **Tolga Öztürk**, Vardiya Amiri · GBZ · 2. vardiya
        - Cem Öz, Hüseyin Kılıç, Gülay Erdem, Volkan Şen, Derya Tekin (forklift ve hat operatörü)
      - **Selin Arslan**, Vardiya Amiri · GBZ · 3. vardiya
        - İsmail Uçar, Rıza Bulut, Sibel Avcı, Okan Güler (forklift ve hat operatörü)
      - **Elif Yıldırım**, Teknik İşler ve Bakım Şefi · GBZ · 1. vardiya
        - **Murat Kaya**, Bakım Teknisyeni (sorter) · GBZ · 1. vardiya
        - **Serkan Aydın**, Bakım Teknisyeni · GBZ · 1. vardiya
        - **Emre Çelik**, Bakım Teknisyeni (akü) · GBZ · 2. vardiya
        - **Hakan Yıldız**, Bakım Teknisyeni · GBZ · 2. vardiya
        - **Oğuz Demir**, Bakım Teknisyeni · GBZ · 3. vardiya
        - **Burak Şahin**, Bakım Teknisyeni · GBZ · 1. vardiya
        - **Uğur Tekin**, Elektrik Teknisyeni · GBZ · 2. vardiya
        - **Fatih Erdem**, Bakım Teknisyeni · GBZ · 3. vardiya
    - **Tamer Gündoğdu**, Fabrika Müdürü · INF
      - **Ceren Akın**, Süreç Geliştirme Uzmanı · INF · 1. vardiya
      - **Tarık Bulut**, Süreç Geliştirme Uzmanı (bakım) · INF · 1. vardiya
      - **Levent Sarı**, Bakım Planlama Uzmanı · INF · 1. vardiya
      - **Yavuz Korkmaz**, Montaj Şefi · INF · 1. vardiya
        - Recep Güler, Aynur Bayram, Cemil Toprak, Songül Eren (montaj operatörü)
      - **Nermin Uysal**, Kalite Kontrol Şefi · INF · 1. vardiya
        - **Bülent Akça**, Kalite Kontrol Teknisyeni · INF · 1. vardiya
        - **Filiz Yaman**, Kalite Kontrol Teknisyeni · INF · 2. vardiya
        - **Gökhan Ergün**, Kalite Kontrol Teknisyeni · INF · 1. vardiya
        - **Hülya Tez**, Kalite Kontrol Teknisyeni · INF · 2. vardiya
        - **İlhan Sevinç**, Kalite Kontrol Teknisyeni · INF · 1. vardiya
        - **Kübra Ay**, Kalite Kontrol Teknisyeni · INF · 2. vardiya
        - **Necati Ulu**, Kalite Kontrol Teknisyeni · INF · 1. vardiya
      - **Sami Durmaz**, Bakım Şefi · INF · 1. vardiya
        - **Erdal Kocabaş**, Bakım Teknisyeni · INF · 1. vardiya
        - **Ömer Çiftçi**, Bakım Teknisyeni · INF · 2. vardiya
        - **Pakize Kaya**, Bakım Teknisyeni · INF · 1. vardiya
        - **Reşat Yazıcı**, Bakım Teknisyeni · INF · 2. vardiya
        - **Tülay Bilgin**, Bakım Teknisyeni · INF · 1. vardiya
        - **Vedat Ilgaz**, Bakım Teknisyeni · INF · 2. vardiya
        - **Yeliz Kandemir**, Bakım Teknisyeni · INF · 1. vardiya
    - **Ahmet Doğan**, Aktarma Deposu Sorumlusu · TZL
      - **Nevzat Coşkun**, Vardiya Amiri · TZL · 1. vardiya
        - Yusuf Kaplan, Berna Işık (forklift operatörü)
    - **Sibel Aslan**, Bölge Depo Müdürü · ANK
      - **Ebru Yılmaz**, Süreç Geliştirme Uzmanı · ANK · 1. vardiya
      - **Fatma Kurt**, Vardiya Amiri · ANK · 1. vardiya
        - Tuncay Er (forklift operatörü)
      - **Oğuz Koç**, Vardiya Amiri · ANK · 2. vardiya
        - Gamze Ural (forklift operatörü)
      - **Hüseyin Şimşek**, Bakım Teknisyeni · ANK · 1. vardiya
    - **Ercan Aslan**, Bölge Depo Müdürü · IZM
      - **Serkan Demir**, Süreç Geliştirme Uzmanı · IZM · 1. vardiya
      - **Tuğba Yıldız**, Vardiya Amiri · IZM · 1. vardiya
        - Duygu Sarı, Emre Kaplan (forklift operatörü)
      - **Alper Çakır**, Bakım Teknisyeni · IZM · 1. vardiya
  - **Can Ergin**, Finans ve Kontrol Müdürü · MRK
    - **Pınar Yalçın**, Bütçe ve Kontrol Uzmanı · MRK
    - **Seda Balcı**, Muhasebe Uzmanı · MRK
  - **Hasan Yıldız**, İnsan Kaynakları Müdürü · MRK
    - **Murat Çetin**, İK ve Ödül Uzmanı · MRK
    - **Nazlı Turan**, Eğitim Uzmanı · MRK
  - **Gülşen Şahin**, Satın Alma Müdürü · MRK
    - **Ebru Aydın**, Satın Alma Uzmanı · MRK
    - **Koray Durmuş**, Tedarikçi Geliştirme Uzmanı · MRK
    - **Aylin Demirci**, Satın Alma Uzmanı · MRK
    - **Batuhan Tok**, Satın Alma Uzmanı · MRK
    - **Cansel Yüce**, Tedarikçi Geliştirme Uzmanı · MRK
    - **Doğukan Oral**, Tedarikçi Geliştirme Uzmanı · MRK
    - **Ezgi Baş**, Tedarikçi Kalite Uzmanı · MRK
    - **Ferhat Kartal**, Tedarikçi Geliştirme Uzmanı · MRK
    - **Gökçe Soylu**, Satın Alma Uzmanı · MRK
  - **Berk Karakaya**, Satış ve Mağazalar Müdürü · MRK
    - Aslı Gök, Bora Ilgın, Canan Ay, Dilek Er, Erol Tan, Feride Su, Gökhan Ay, Hale Oran, İlker Saç, Jale Kum, Kenan Tuz, Lale Ova (mağaza müdürü)
  - **Ayşe Çelik**, BT Müdürü · MRK
    - **Deniz Aksoy**, BT Destek Uzmanı · GBZ · 1. vardiya
    - **Kaan Aydemir**, BT Destek Uzmanı · GBZ · 1. vardiya
    - **Tolga Demir**, Ağ Sorumlusu · GBZ · 1. vardiya
    - **Selin Koç**, BT Destek Uzmanı · GBZ · 2. vardiya
    - **Onur Yıldız**, BT Destek Uzmanı · TZL · 2. vardiya
    - **Gizem Arslan**, BT Destek Uzmanı · IZM · 3. vardiya
    - **Elif Kaya**, WMS Uzmanı · GBZ · 1. vardiya
    - **Murat Özkan**, Entegrasyon Uzmanı · GBZ · 1. vardiya
    - **Derya Güneş**, WMS Uzmanı · GBZ · 1. vardiya
    - **Zeynep Aydın**, WMS Uzmanı · GBZ · 2. vardiya
    - **Emre Tuncer**, Raporlama Uzmanı · GBZ · 2. vardiya
    - **Hakan Polat**, WMS Uzmanı · GBZ · 3. vardiya

Süreç geliştirme uzmanları bağlı oldukları depo ya da fabrika müdürüne raporlar; İvme'de bölüm sorumlusu onlardır, kazancı onlar girer, depo/fabrika müdürü onaylar. Merkezdeki Süreç Geliştirme birimi (Arda Özen) öneri sistemini yürütür ve puanlar.

## Olay takvimi

- **2026-03-09** · Mal kabulde 08.00 yığılması (GBZ): Randevu sistemi bütün tedarikçilere 08.00'i veriyor (randevuyu ayarlayan uğraşmamak için böyle yapıyor); kapıda koli yığılıyor, Mal Kabul Takım Lideri 'adamım az' diyor. Rampa sayısı sabit olduğu için sorun kişi değil kapasite.
- **2026-04-06** · Kapasite Planlama randevuları araç tipine ve saate böldü (GBZ): Randevu dilimleri koli kapasitesine göre gün içine yayıldı; kapıda bekleme yarıya indi.
- **2026-06-15** · Sorter (SR-01) uzun duruşu (GBZ): PLC arızası Murat Kaya izindeyken çıktı; yedeği Serkan Aydın'ın sorter deneyimi azdı, onarım normalin üç katı sürdü. Tek kişiye bağımlılık görünür oldu.
- **2026-09-01** · Bölge depoları birleşme fizibilitesi başladı (MRK): Ankara, İzmir ve Tuzla'nın tek bölge merkezinde birleşmesi; kirala, satın al, yap seçenekleri karşılaştırılıyor.
- **2026-11-20** · Kasım indirimi sevkiyat zirvesi (GBZ): Günlük sevkiyat normalin 1,8 katına çıktı; ek vardiya ve geçici personel.

## Satış (2026)

2026 toplam ciro yaklaşık **789 milyon ₺**. Mevsimsellik: Kasım indirimi en yüksek, Ocak en düşük, bahçe ürünleri nisan–temmuz.

| Kategori | Ciro (milyon ₺) |
|---|---|
| Mobilya | 267 |
| Ev tekstili | 134 |
| Mutfak | 118 |
| Dekorasyon | 86 |
| Aydınlatma | 79 |
| Banyo | 63 |
| Bahçe ve balkon | 43 |

| Mağaza | Ciro (milyon ₺) |
|---|---|
| Ümraniye (İstanbul) | 96 |
| Çankaya (Ankara) | 80 |
| Bakırköy (İstanbul) | 75 |
| Bornova (İzmir) | 72 |
| Nilüfer (Bursa) | 69 |
| Muratpaşa (Antalya) | 66 |
| Kadıköy (İstanbul) | 64 |
| Etimesgut (Ankara) | 58 |
| Karşıyaka (İzmir) | 56 |
| Selçuklu (Konya) | 53 |
| İzmit (Kocaeli) | 53 |
| Tepebaşı (Eskişehir) | 48 |

## Ekipman

FL-01 (GBZ, Mal kabul), FL-02 (GBZ, Mal kabul), FL-03 (GBZ, Mal kabul), FL-04 (GBZ, Sevkiyat), FL-05 (GBZ, Sevkiyat), FL-06 (GBZ, Sevkiyat), FL-07 (GBZ, Ana depo), FL-08 (GBZ, Ana depo), RT-01 (GBZ, Yüksek raf), RT-02 (GBZ, Yüksek raf), RT-03 (GBZ, Yüksek raf), RT-04 (GBZ, Yüksek raf), KV-01 (GBZ, Mal kabul), KV-02 (GBZ, Ana depo), KV-03 (GBZ, Sevkiyat), SR-01 (GBZ, Sevkiyat), ST-01 (GBZ, Sevkiyat), ST-02 (GBZ, Sevkiyat), TP-01 (GBZ, Toplama), TP-02 (GBZ, Toplama), TP-03 (GBZ, Sevkiyat), KP-01 (GBZ, Bakım atölyesi), FL-21 (TZL, Aktarma alanı), FL-22 (TZL, Aktarma alanı), FL-31 (ANK, Mal kabul), FL-32 (ANK, Sevkiyat), RT-31 (ANK, Ana depo), KV-31 (ANK, Toplama), FL-41 (IZM, Mal kabul), FL-42 (IZM, Sevkiyat), RT-41 (IZM, Ana depo).

Arıza türleri, bakım periyotları ve uzmanlıklar Arıza Defteri'nin kataloğundadır (TPM ailesi aynı kodları kullanır).
