# Diyalog Atölyesi proje dosyası

Diyalog Atölyesi, yöneticiler için doğru soru sorma pratiğidir. Karşındaki karakter bildiğini ancak doğru soruya anlatır; 5 soruda kök nedeni bulursun ve her sorun puanlanır. Kaynaklar: diyalog-atolyesi `docs/PROJE.md`, `docs/NASIL_CALISIR.md`, `docs/MULAKAT.md`. Canlı: diyalog.ysfdurak.com.

## Bir bakışta

### Diyalog Atölyesi tek ekranda
**Nerede:** diyalog.ysfdurak.com
**Ne işe yarar:** Günün senaryosunu tek düğmeyle açar, altta sektöre ve alana göre bütün senaryoları listeler.
**Ekran:** diyalog/ana.webp | Ana sayfa: günün senaryosu, kalan hak ve sektör süzgeçleri (yerel deneme modu)
**Sayılar:** Senaryo = 166 (5 sektör, 8 alan); Kök neden = 3 (senaryo başına); Soru hakkı = 5; Günlük hak = kişi başına 3, aynı bağlantıdan 15, site geneli 30
**Anahtar:** 166 senaryo, 5 soru, kök neden

## Ürün

### Hangi sorunu çözüyor?
**Ne işe yarar:** Yöneticilikte hata çoğu zaman yanlış cevap değil, yanlış sorudur. "Ekip mi isteksiz?" diye sorarsan "biraz isteksiz" cevabını alırsın, asıl neden saklı kalır.
**Senaryo:** Gece vardiyasında verim %18 düştü. İlk sorun ne olmalı? → "Verim düşmeden önce ne değişti?" Bu soru yeni adresleme düzenini ortaya çıkarır. "Neden yavaşsınız?" ise karşındakini savunmaya geçirir.
**Anahtar:** yanlış soru, suçlayan soru, ne değişti

### Kimin için, nasıl oynanır?
**Ne işe yarar:** Yöneticiliğe hazırlanan ya da ekip yöneten kişi için. Hesap yok, kurulum yok.
**Akış:** Senaryo seç → durumu ve rolünü oku → en çok 5 soru sor → kök nedeni tahmin et → raporu oku → zayıf soruyu yeniden yaz
**Ekran:** diyalog/oturum.webp | Konuşma: açık soru bilgiyi açıyor, "Ekip isteksiz mi?" boş cevap alıyor
**Anahtar:** rol, beş soru, tahmin

### Rakiplerden farkı
**Ne işe yarar:** Genel bir sohbet botu istediğin her şeyi hemen söyler ve ölçmez. Burada bilgi saklıdır, açılması sorunun kalitesine bağlıdır.
**Alternatifler:** Kovuldun (Türkçe, ikna oyunu), Yoodli, Exec ve Mursion (İngilizce, kurumsal). Türkçe olup soru sormayı ölçen bireysel bir araç boşluğu hedeflendi.
**Anahtar:** saklı bilgi, ölçülen soru, Türkçe

## Çalışma mantığı

### Karakter ne zaman konuşur?
**Nerede:** `senaryolar/*.json` → gizli bilgiler
**Ne işe yarar:** Her bilginin bir açılma koşulu var. Yapay zekâ karakteri konuşturur ve hangi bilginin açıldığını bildirir. Senaryoda tanımlı olmayan bir bilgiyi "açtım" derse kod yok sayar.
**Anahtar:** gizli bilgi, açılma koşulu, kod denetimi

### Puanı kim veriyor?
**Nerede:** `src/cekirdek/puanlama.js`
**Ne işe yarar:** Beş boyut var. Açık uçluluk, varsayımsızlık ve bilgi keşfini kod hesaplar. Derinleşmeyi ve sonucu yapay zekâ yazılı ölçüte göre puanlar. Toplamı her zaman kod hesaplar.
**Ekran:** diyalog/rapor.webp | Rapor: toplam skor ve boyutların ağırlıkları
diyalog/dayanak.webp | "Neden bu puan?" açılınca puanı düşüren kendi sorun görünür
**Anahtar:** beş boyut, kodla hesap, dayanak

### Aynı senaryo neden yeniden oynanır?
**Ne işe yarar:** Her senaryonun üç kök nedeni var. Tekrar oynayınca oynamadığın gelir; eski raporu hatırlamak işe yaramaz. Gelişim grafiği yalnız ilk denemeyi sayar.
**Alternatifler:** Tek kök neden: rapor cevabı gösterdiği için senaryo bir kez oynanınca biterdi.
**Anahtar:** varyant, 498 oturum, ilk deneme

### Hak ne zaman düşüyor?
**Nerede:** `src/cekirdek/oturum.js` → `soruSor`
**Ne işe yarar:** Günlük hak ilk soruda düşer. Eskiden oturum açılırken düşüyordu; hiç soru sormayan biri 30 oturumu saniyeler içinde açıp siteyi herkese kapatabiliyordu.
**Senaryo:** Rampa randevusu alan tır gelmezse rampa dolu sayılmalı mı? → Hayır, rampa tır yanaşınca dolar. Hak da ilk soruda düşer, çünkü para o anda harcanır.
**Anahtar:** ilk soru, boş oturum, IPv6 bloğu

### Sayfa yenilenirse ne olur?
**Ne işe yarar:** Telefonda başka uygulamaya geçince sekme baştan yüklenebilir. Konuşma sunucuda 45 dakika durur, ana sayfada "Yarım kalan konuşmana dön" çıkar.
**Dikkat:** Sekmede konuşma metni değil yalnız rastgele bir kimlik saklanır. Sekme kapatılırsa dönüş yolu da gider.
**Ekran:** diyalog/yarim-konusma.webp | Yenilenen sayfada yarım konuşma kutusu: dön ya da bırak
**Anahtar:** yarım konuşma, 45 dakika, yalnız kimlik

### Zayıf soruyu yeniden denemek
**Nerede:** Rapor → Bu soruyu yeniden dene
**Ne işe yarar:** Konuşmayı baştan oynamadan tek soruyu yeniden yazarsın. Sorunun açık uçlu olup olmadığı ve suçlama taşıyıp taşımadığı kurallarla denetlenir.
**Senaryo:** "Neden işinizi düzgün yapmıyorsunuz?" açık uçlu bir soru. İyi mi? → Hayır, suçluyor. Biçim doğru, etkisi yanlış; "İşin hangi adımı aksıyor?" aynı konuyu suçlamadan açar.
**Anahtar:** tek soru, açık ama suçlayan, kural denetimi

## Mimari ve teknoloji

### Yapı
**Ne işe yarar:** Bütün kurallar tek yerde, oturum servisinde. Web sayfası da Claude bağlantısı (MCP) da aynı servisi çağırır. Kural değişince ikisi birden değişir.
**Alternatifler:** Express, React ve PostgreSQL elendi: üç ekran ve birkaç sayaç için fazla. Yerleşik Node ve SQLite yetti.
**Anahtar:** tek servis, iki kapı, SQLite

### Sahte model
**Ne işe yarar:** Testler ve yerel deneme yapay zekâ çağırmaz; kurallı bir program karakterin yerine geçer. Ücret yok, sonuç hep aynı.
**Dikkat:** Sahte modelde geçen senaryo gerçek modelde farklı davranabilir. Yeni senaryoların gerçek modelle oynandığına dair kayıt yok.
**Anahtar:** ücretsiz test, sabit sonuç, gerçek modelle deneme eksik

## Ürün kararları

### Gizlilik
**Ne işe yarar:** Konuşma diske yazılmaz, yalnız bellekte durur ve 45 dakika sonra silinir. Sorular yanıt için Anthropic'e gider; bu ilk soruda yazar.
**Alternatifler:** Konuşmayı saklamak eski oturumlara dönmeyi sağlardı. Saklanmayan metin sızmaz.
**Anahtar:** kayıt yok, ilk soruda uyarı, anonim özet

### Hesap neden yok?
**Ne işe yarar:** Adres açılır, konuşma başlar. Gelişim grafiği tarayıcıda durur; sunucu seni yalnız günlük sınır için rastgele kimlikli bir çerezle ayırt eder; aynı bağlantının toplamında ağ adresinin geri çevrilemeyen özetine bakar. İkisi de 2 gün sonra silinir ve bu özet 2 gün sonra silinir.
**Alternatifler:** Hesap, gelişimi telefona da taşırdı. Karşılığında parola, kişisel veri ve silme talebi yönetmek gerekirdi.
**Dikkat:** Hak kişi başınadır (çerezle); aynı ağın toplamı günde 15'tir.
**Anahtar:** hesapsız, adres özeti, ortak ağ

### Para nasıl sınırlanıyor?
**Ne işe yarar:** Kişi başına 3, site genelinde 30 oturum. Kredi biterse canlı oturum kapanır, sana bildirim gelir, kredi yüklenince kendiliğinden açılır. En dışta Anthropic hesabındaki aylık sınır var.
**Anahtar:** günlük sınır, kredi bildirimi, aylık tavan

## Kalite

### Testler ve sınırlar
**Ne işe yarar:** 82 birim ve sunucu testi var (24 Aralık 2026). Tarayıcı testleri İngilizceyi, telefonu ve yarım konuşmayı dener. Yük testinde 1.000 kullanıcı koştu; 500 açık oturum sınırına takılanlar %10 oldu.
**Dikkat:** Puanlar uzman bir eğitmenin puanlarıyla karşılaştırılmadı. Bugün yön gösterir, ölçüm sayılmaz.
**Senaryo:** Mülakatçı "puanlama güvenilir mi?" diyor. → Üç boyut kodla hesaplanıyor, her puanın dayandığı soru görünüyor. Uzman karşılaştırması eksik, sıradaki iş o.
**Anahtar:** 82 test, 500 oturum sınırı, uzman onayı eksik
