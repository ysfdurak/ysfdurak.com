# Tasarım ve ürün el kitabı

Bir uygulamanın teknik olarak doğru çalışması yetmez: kullanıcı ilk 10 saniyede ne yapacağını anlamalı, sahadaki işin gerçek akışına uymalı ve benzerlerinden bir nedenle ayrılmalı. Bu el kitabı tasarımcı, ürün yöneticisi ve alan uzmanı bakışını anlatır.

## Ürün bakışı

### Ürün hangi sorunu çözüyor? (tek cümle)
**Nerede:** README'nin ilk satırı, proje sayfası, mülakatın ilk dakikası
**Ne işe yarar:** "Kim, hangi durumda, neyi yapamıyor, bu ürün bunu nasıl değiştiriyor" tek cümlede söylenemiyorsa ürün henüz net değildir.
**Nasıl:** Kalıp: "[Kullanıcı], [durum]da [sorun] yaşıyor; [ürün] bunu [nasıl] çözüyor, sonuç [ölçülebilir fark]."
**Senin projelerinde:** Emanet: "Bir işi tek kişi biliyorsa o kişi ayrılınca iş durur; Emanet bu bağımlılığı destek çağrılarından ölçüp eğitim planına çeviriyor."
**Anahtar:** kim, sorun, nasıl, ölçülebilir fark

### Ürünü farklılaştıran şey
**Nerede:** Rakip ve alternatif karşılaştırması
**Ne işe yarar:** Kullanıcının bugün ne yaptığına (Excel, e-posta, hazır ürün, hiçbir şey) göre neden bunu seçeceğinin cevabı. Farklılık çoğu zaman özellik sayısı değil: odak (tek işi çok iyi), veri gizliliği, kurulum kolaylığı, maliyet, yerel dil ve mevzuat, sahaya uyum.
**Senin projelerinde:** Measure Sieve: dosya tarayıcıdan çıkmıyor ve kurulum yok (Measure Killer gibi araçlar kurulum ister); İvme: Türkçe süreç, KVKK'ya uygun anonimlik, kurumun kendi sunucusunda tek paket; Emanet: kişiye bağımlılığı verisiyle ölçmesi.
**Senaryo:** Mülakatçı "Measure Killer zaten var, bunu neden yaptın?" diyor. → Karşılaştırmayı kullanıcının kısıtı üzerinden kur: kurum bilgisayarına program kurulamıyor ve dosya dışarı çıkamıyorsa tarayıcıda yerel çalışan araç tek seçenek; ayrıca devir belgesi ve soyağacı gibi işler kapsamda. Rakibin güçlü yanını da kabul et.
**Karşılaştırma:** Odak: tek işi çok iyi yapmak
Gizlilik: veri cihazdan ya da kurumdan çıkmaz
Kurulum: tarayıcıda açılır ya da tek paket
Yerellik: Türkçe, KVKK, sahaya uygun kurallar
**Anahtar:** bugün ne yapıyor, odak, gizlilik, kurulum, yerellik

### En küçük işe yarar ürün (MVP) ve kapsam
**Nerede:** Kapsam belgesi
**Ne işe yarar:** İlk sürümde ana sorunu çözen en küçük işlev seti; "olsa güzel olur"lar sonraya. Kapsam belgesinde "yapmayacaklarımız" listesi de yazılır.
**Anahtar:** ana sorun, en küçük set, yapmayacaklarımız

### Roller ve görevler
**Nerede:** Kapsam belgesi, kullanıcı gözüyle inceleme
**Ne işe yarar:** Her rol için 3–5 gerçek görev ve hedef adım sayısı (ör. "çağrı açmak en fazla 3 adım"). Ekranlar görevlere göre kurulur, kod yapısına göre değil.
**Senin projelerinde:** İnceleme rolleri: ilk kez gelen, günlük kullanıcı, yönetici, mülakatçı, erişilebilirlik, alan uzmanı.
**Anahtar:** rol, gerçek görev, adım sayısı

### Ölçüm: ürün kullanılıyor mu?
**Nerede:** Ortak ölçüm servisi, huni
**Ne işe yarar:** Ziyaretçi hangi ekrana gitti, nerede bıraktı (huni), hangi işlemi yaptı. Karar sezgiyle değil veriyle; kişisel veri toplamadan (ekran ve işlem adları sabit).
**Senin projelerinde:** `olcum.ysfdurak.com`; "veri dışarı gitmez" sözü veren projede ölçüm hiç yok, karar `kapsam.json`'da.
**Anahtar:** huni, bırakma noktası, kişisel veri yok, söz veren projede yok

## Tasarımcı bakışı

### Görsel hiyerarşi
**Nerede:** Her ekran
**Ne işe yarar:** Göz önce en önemliye gitmeli: büyük başlık, tek belirgin ana düğme, ikincil işler sönük. Her şey kalınsa hiçbir şey kalın değildir.
**Nasıl:** Ekranı bulanık görüntüle (ya da uzaktan bak): yine de ana eylem seçiliyorsa hiyerarşi doğru.
**Akış:** Tek cümle amaç (bu ekran ne için) → tek belirgin ana düğme → önemli sayı ya da sonuç → ikincil işler sönük → ayrıntı açılır bölümde
**Anahtar:** ana eylem tek, boyut ve renk, ikincil sönük

### Tutarlılık ve tasarım sistemi
**Nerede:** Renk, yazı tipi, boşluk ve bileşen kuralları
**Ne işe yarar:** Aynı iş her yerde aynı görünür: ana düğme hep aynı renk, tehlikeli işlem hep kırmızı ve onaylı. Tasarım sistemi bu kuralları bir yerde toplar; yeni ekran hızlanır, kullanıcı öğrendiğini tekrar kullanır.
**Senin projelerinde:** ysfdurak.com projelerinde ortak görünüm; Ünite Atölyesi'nde her ünitenin kendi rengi ama aynı bileşenler.
**Anahtar:** aynı iş aynı görünüm, tasarım sistemi, renk anlamı

### Boş durum, yükleniyor, hata
**Nerede:** Her liste ve her işlem
**Ne işe yarar:** İlk açılışta liste boşsa "henüz yok, şuradan ekle" demeli; işlem sürerken yükleniyor göstermeli; hata olunca ne olduğunu ve ne yapılacağını kullanıcı diliyle söylemeli ("Bağlantı koptu, kaydın bu cihazda duruyor").
**Senin projelerinde:** İvme 1.0.2'de kurum kurulumu boş başladığı için Tanımlar'a 10 adımlık "İlk kurulum" listesi eklendi: boş ekran yönlendiren ekran oldu.
**Anahtar:** boş durum yönlendirir, yükleniyor, hata kullanıcı diliyle

### Kullanıcının dili, kodun dili
**Nerede:** Ekran metinleri
**Ne işe yarar:** Ekranda kod terimi değil kullanıcının sözcüğü: "partition" değil "veri kaynağı", "commit" değil "kaydet". Menü kalemleri ürünün parça adıyla değil kullanıcının sorusuyla adlandırılır ("Kim neyi biliyor?").
**Anahtar:** kullanıcı sözcüğü, jargon yok, soru gibi menü

### Erişilebilirlik
**Nerede:** Her arayüz
**Ne işe yarar:** Klavyeyle kullanılabilirlik, ekran okuyucu etiketleri, yeterli kontrast, yalnız renge dayanmayan bilgi (yeşil/kırmızının yanında ✓/✗), dokunma hedefi en az 44 px.
**Anahtar:** klavye, etiket, kontrast, yalnız renk değil

### Mobil öncelik ve okunabilirlik
**Nerede:** CSS ve içerik
**Ne işe yarar:** Telefonda tek sütun, kısa metin, başparmağın ulaştığı yerde ana düğme. Uzun açıklama açılır bölüme.
**Senin projelerinde:** Her ekran 390 px'te ölçülüyor; ilk ekranda kaç eylem olduğu ve sayfa yüksekliği sayılıyor.
**Anahtar:** tek sütun, başparmak, açılır bölüm, 390 px

## Alan uzmanı bakışı

### Gerçekçilik: sayının kaynağı
**Nerede:** Ekrandaki her süre, eşik, oran
**Ne işe yarar:** Sahayı bilen biri "bu iş gerçekte böyle yürümez" demesin. Koddaki sabit sayıların kaynağı ya veridir ya kullanıcının girebileceği bir ayar; ikisi de değilse "tahmini" diye işaretlenir.
**Senin projelerinde:** Emanet'te konu süreleri ayarlanabiliyor (`konu_suresi_ayarla`); depo çalışanının iş varken eğitime çekilemeyeceği kısıtı eğitim takvimine (kişi başı haftalık ve günlük sınır) yansıdı.
**Anahtar:** veri ya da ayar, tahmini işareti, saha kısıtı

### Rapor mu, süreç mi?
**Nerede:** Özellik tasarımı
**Ne işe yarar:** Bir özellik tek seferlik "rapor" gibi görünür ama gerçekte süreçtir (devir, eğitim, onay): aşamaları, sorumlusu, tarihi ve gerçek kayda dayanan tamamlanma ölçütü olmalı.
**Senin projelerinde:** Emanet'te devir: başlatma, plan takibi, devir dosyası, durum; tamamlanma beyanla değil gerçek çağrı kaydıyla.
**Anahtar:** süreç, aşama, sorumlu, gerçek kayıt ölçütü

### Kullanıcı gözüyle inceleme
**Nerede:** İlk arayüz bitince, yeni ekran eklenince
**Ne işe yarar:** Teknik testin yakalayamadığını bulur: "ben burada ne yapacağım?" Roller görevlerle gezilir, ölçülür (390 ve 1350 px), bulgu önce tek cümlelik teşhisle sunulur.
**Senin projelerinde:** `kullanici-gozuyle-inceleme` becerisi her projede çalışıyor.
**Akış:** Roller ve görevler yazılır → 390 ve 1350 px'te ölçülür (eylem sayısı, yükseklik) → görevle gezilir, takılan yerler not edilir → tek cümlelik teşhis → öncelikli bulgular → kullanıcı onayıyla uygulama → aynı görevlerle yeniden ölç
**Anahtar:** görevle gez, ölç, teşhis, rol
