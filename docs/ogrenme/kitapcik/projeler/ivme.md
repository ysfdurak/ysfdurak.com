# İvme proje dosyası

İvme bir çalışan önerisi ve kaizen yönetim sistemi: öneriden ödüle tek akış. Şirketindeki sistemin sorunlarını gördün ve "bir öneri sistemi nasıl olmalı" sorusuna, şirkete ait hiçbir şey içermeyen genel bir ürünle cevap verdin. Kaynaklar: ivme `docs/PROJE.md`, `docs/MCP_REHBERI.md`, `kurulum/KURULUM.md`. Canlı: ivme.ysfdurak.com (TR), ivme-en.ysfdurak.com (EN).


## Bir bakışta

### İvme tek ekranda
**Nerede:** ivme.ysfdurak.com → rol seç → Çalışma merkezi
**Ne işe yarar:** Herkes girişte "sırada ne var?" sorusunun cevabını görür: üzerindeki öneriler, bekleyen işler, ekip kazancı. Demo rol seçerek şifresiz açılır.
**Ekran:** ivme/calisma-merkezi.webp | Çalışma merkezi: sıradaki işler ve bekleyen birimler
ivme/giris.webp | Demo girişi: rol seç, hemen dene
**Sayılar:** Aşama = 8; Otomatik test = 55 grup; Denenen veri = 10.003 öneri; Kontrast ihlali = 734 → 0
**Anahtar:** çalışma merkezi, sıradaki iş, rol seçimi

## Ürün

### Hangi sorunu çözüyor?
**Ne işe yarar:** Öneri sistemleri çoğunlukla dört nedenle ölür: öneren ne olduğunu göremez, öneri birinin masasında bekler, kazanç ölçülmez, geri bildirim gelmez. İvme her öneriyi aşamalarla izler, bekleyen işi sorumlusuna ve müdürüne gösterir, kazancı onaylatır ve puanı ödüle bağlar.
**Anahtar:** göremez, bekler, ölçülmez, geri bildirim yok

### Kimin için, akış nasıl?
**Ne işe yarar:** Öneren çalışan (telefon), değerlendirici ve müdür (masaüstü), İK (ödül), sistem yöneticisi. Aşamalar: Ön değerlendirme → Bölüm değerlendirmesi → Aksiyon planlama → Uygulamada → Kazanç girişi → Kazanç onayı → Puanlama → Tamamlandı. Kapanışlar: Reddedildi, İptal, Uygulanamadı.
**Dikkat:** "Başlat / bitir" düğmesi yok: son açık aksiyon kapanınca öneri kazanç girişine geçer. Uygulanamayan öneri kazanç adımına gitmez, ayrı durumda kapanır.
**Akış:** Ön değerlendirme → Bölüm değerlendirmesi → Aksiyon planlama → Uygulamada → Kazanç girişi → Kazanç onayı → Puanlama → Tamamlandı
**Ekran:** ivme/oneri-detayi.webp | Öneri detayı: aşama, sıradaki adım, gecikme ve geçmiş
**Anahtar:** sekiz aşama, telefon ve masaüstü, uygulanamadı ayrı kapanış

### Rakiplerden farkı
**Ne işe yarar:** Kurumsal öneri modülleri (büyük İK ve kalite paketlerinin parçaları) pahalı, İngilizce ve süreç olarak genel. İvme: Türkçe ve İngilizce, kurumun kendi sunucusunda tek paket, KVKK'ya uygun anonimlik (anonim önerenin adı yalnız İK'ya ve kendisine), kurala bağlı ve izlenebilir ödül, kuruma özgü listeler (öneri sınıfı, ret nedeni, kazanç türü) ekrandan yönetiliyor.
**Ekran:** ivme/durum-panosu.webp | Durum panosu: aşamalara göre bekleyen ve geciken öneriler
ivme/rapor-olusturucu.webp | Rapor oluşturucu: kazanç ve puan raporları, Excel
**Anahtar:** Türkçe, kurum sunucusu, anonimlik, izlenebilir ödül, Tanımlar ekranı

### Senin koyduğun kurallar
**Ne işe yarar:** "Bölüm" kişinin departmanı değil önerinin gittiği iş alanı (Mal Kabul, Depolama) ve her bölümün tek sorumlusu var. Devir geri alınabilir. Vardiya alanı yok, yerine Lokasyon. Organizasyon müdürlük → direktörlük → genel müdürlük, üst seviyeler isteğe bağlı. Mağaza uygulaması yok, telefonda web yeterli.
**Anahtar:** bölüm iş alanı, tek sorumlu, geri alınabilir devir, lokasyon

### Kör testte aldığın kararlar
**Nerede:** `docs/PROJE.md` → bölüm 5f; `lib/workflow.ts` → `correct`, `spread`, `gainEdit`
**Ne işe yarar:** 29 Aralık 2026'da bütün rollerle denedin ve kuralları değiştirdin. Öneri tipini bölüm sorumlusu kabulde seçer. Yanlış bölüm doğrudan düzeltilir, yönlendirme hakkı harcanmaz. Müdür kazancı gerekçeyle değiştirir, girene haber gider. Parasal olmayan kazançta tutar sorulmaz. Anonim öneride departman da gizlidir.
**Dikkat:** Puan tablosu, ödül ve organizasyon kendiliğinden kaydedilmez, "Uygula" ister: yarım tablo o sırada puanlanan öneriyi bozar. Öteki listeler alandan çıkınca kaydedilir. İkisi de geri alınır.
**Senaryo:** Yeni bölüm açıldı, sorumlusu daha belli değil, bir öneri geldi. → Öneri havuzda bekler, yöneticinin ana sayfasında iş olarak görünür; sorumlu atanınca kendiliğinden ona geçer.
**Anahtar:** öneri tipi, doğrudan düzeltme, müdür kazancı, havuz, Uygula

### Ön değerlendirici karardan sonra neyi görür?
**Nerede:** `lib/model.ts` → `canSee`; `lib/veri/arsiv.ts` → `gorur`
**Ne işe yarar:** Kararını verdiği öneri listesinden çıkar. Kendi önerilerini ve ona iş düşenleri görür; öneri yeniden ona gelirse geri döner. 30 Aralık 2026'da sen karar verdin.
**Dikkat:** Kural iki yerde yazılı: biri kodda, biri veritabanı sorgusunda. Yalnız biri değişirse küçük ve büyük kurulum farklı liste gösterir. `tests/buyuk-veri.integration.cjs` ikisini her rolde karşılaştırır. Bedeli: ön değerlendirici verdiği kararın sonucunu izleyemez.
**Alternatifler:** Yönlendirme listesini müdürlüğe daraltmak da konuşuldu ve seçilmedi, çünkü geçici olarak vekâlet eden biri başka müdürlükten olabilir.
**Senaryo:** Ön değerlendirici öneriyi kabul etti. → Öneri ekranından kalkar, bölüm sorumlusunun işlerine düşer.
**Anahtar:** canSee, gorur, tek adımı yapan rol, vekâlet

### Yanlış girdim, geri alabilir miyim?
**Nerede:** Öneri ayrıntısı → Düzelt, Geri çek; `lib/model.ts` → `ownerCanChange`
**Ne işe yarar:** Değerlendirme başlamadıysa öneren metni düzeltir ya da öneriyi geri çeker. Kayıt silinmez, "İptal edildi" olur; eski metin geçmişte kalır.
**Dikkat:** Biri yönlendirir, yorum yazar ya da revizyon isterse kapanır; o zaman yorum yazılır.
**Senaryo:** Çalışan aynı öneriyi iki kez gönderdi. → İkincisini kendisi geri çeker. 24 Aralık 2026'dan önce bunu yalnız yönetici ve müdür yapabiliyordu, yanlış kayıt değerlendiricinin önünde bekliyordu.
**Anahtar:** geri çek, düzelt, değerlendirme başlayınca kapanır

## Çalışma mantığı

### Komut modeli ve saf çekirdek
**Nerede:** `lib/workflow.ts` → `applyCommand`
**Ne işe yarar:** Arayüz bir komut gönderir (`{action: "accept", id: "KZ-2026-0013", version: 41}`). Sunucu çalışma alanını okur, `applyCommand` kuralları uygular (yetki, aşama, geçiş), sürüm tutuyorsa yazar. Bütün iş kuralı tek bir saf fonksiyonda: sunucuya ve arayüze dokunmadan test edilir (34 komutla bütün yaşam döngüsü ≈1,3 sn).
**Alternatifler:** Her iş için ayrı uç ve dağınık kurallar: kural birden çok yerde kopyalanır, test zorlaşır.
**Akış:** Arayüz komut gönderir {action, id, version} → oturum ve Origin denetimi → applyCommand: yetki, aşama, geçiş kuralı → sürüm tutuyor mu (WHERE version=?) → yaz, tutmuyorsa 409 çakışma
**Anahtar:** komut, saf fonksiyon, sürüm denetimi, tek yerde test

### Görünürlük ve anonimlik
**Nerede:** `lib/model.ts` → `canSee`, `redactProposal`, `redactSideRecords`
**Ne işe yarar:** Kim neyi görür sorusu tek yerde; web, ekler, yorumlar ve MCP aynı kuralı kullanır. Anonim önerinin ödül kaydında alıcı yalnız İK'ya (ödeme için) ve önerenin kendisine görünür; devir kayıtları anonim kimliği ele vermesin diye süzülür.
**Dikkat:** Küçük ekipte içerikten tahmin engellenemez; arayüz bunu açıkça yazıyor.
**Anahtar:** canSee, tek yerde, anonim ödül İK, içerikten tahmin sınırı

### Benzer öneri ve puanlama
**Nerede:** `lib/similar.ts`, `lib/rewards.ts`
**Ne işe yarar:** Benzer öneri: küçük harf → dolgu kelimeleri at → çekim eklerini ayır → eş anlamlılar → az geçen kelimeye çok ağırlık (TF-IDF), başlık daha ağır. Ödül: puandan ve kazançtan kurala göre önerilir, İK onaylar; ödül kaydı kuralın o anki kopyasını saklar, sonradan yeniden hesaplanabilir. Paylar tam kuruşa yuvarlanır, toplam onaylanan tutara eşit.
**Alternatifler:** Gömme (embedding) modeli: öneri içeriği dış servise gider, kurala aykırı; `lib/similarity.ts` şirket içi model eklenebilecek şekilde hazır.
**Anahtar:** ek ayırma, TF-IDF, kural kopyası, kuruş paylaştırma

## Mimari ve teknoloji

### Neden Cloudflare Workers + D1?
**Ne işe yarar:** Ücretsiz katmanda çalışır, sunucu yönetimi yok, alan adı zaten Cloudflare'de, GitHub'a gönderince kendiliğinden yayınlanır.
**Alternatifler:** VPS + PostgreSQL: gerçek kurum kullanımında önerilen yol, demo için gereksiz yük.
**Senin projelerinde:** Kurum için iki yol: kurumun Cloudflare hesabı (Workers + D1, Time Travel ile 30 gün yedek) ya da kurumun kendi sunucusu (Docker içinde workerd, veri birimde SQLite dosyası). Karar ölçütü: veri kurum ağında kalmalı mı?
**Anahtar:** ücretsiz katman, yönetim yok, otomatik yayın, iki kurulum yolu

### Neden React + Vinext + TypeScript?
**Ne işe yarar:** Vinext, Next.js tarzı `app/api/.../route.ts` yapısını Workers üzerinde çalıştırır; TypeScript kural kodundaki tür hatalarını erken yakalar.
**Alternatifler:** Saf Next.js (Workers'ta zahmetli).
**Dikkat:** `app/uygulama.tsx` ≈7.350 satır, fazla büyük; ekranlara bölünmesi sırada.
**Anahtar:** Vinext, route.ts, TypeScript, büyük sayfa dosyası

### Veri modeli: öneri başına bir satır
**Nerede:** `lib/store.ts`; tablolar: `ws_proposal`, `ws_doc`, `ws_audit`
**Ne işe yarar:** Her öneri ayrı satırdır; ayar, matris ve ödül ayrı parçalarda, işlem geçmişi yalnız eklenen ayrı tablodadır. Kurum kaydı `main`, demo ziyaretçisi `v:<uuid>`.
**Senin projelerinde:** İlk sürümde bütün veri tek satırda tek JSON'du ve ≈800 öneride doluyordu. 2.0.0'da (10 Aralık 2026) bölündü. 1000 kişilik testte çakışma 2.192'den 0'a indi.
**Alternatifler:** Tek JSON: pilotu hızlı kurdurdu, ama her kayıtta bütün veri okunup yazılıyordu.
**Anahtar:** satır başına öneri, tek JSON'dan geçiş, çakışma 0

### Büyük veri: dar tablo, kelime dizini, sayfa sayfa eski kayıt
**Nerede:** `lib/veri/arsiv.ts`, `lib/veri/benzer-dizin.ts`, `app/use-arsiv.tsx`; tablolar: `ws_liste`, `ws_kisi`, `ws_kelime`
**Ne işe yarar:** Süzme ve sayım, öneri başına ~3 KB metni okumadan dar bir tablodan cevaplanır. Tabloyu uygulama değil, veritabanı tetikleyicileri doldurur; unutulan yazma yolu olmaz. Benzer öneri, kitabın arkasındaki dizin gibi önceden yazılmış kelime listesinden bulunur. Açılışta açık işler ve en yeni 1.000 kapanmış öneri gelir, eskiler istendikçe iner; toplamlar özet sorgusundan geldiği için baştan doğrudur.
**Senin projelerinde:** 100.000 öneride müdürün ekranı 8,6 sn'den 0,5 sn'ye, yöneticininki 22 sn'den 0,9 sn'ye, benzer öneri araması 16 sn'den 0,06 sn'ye indi (27 Aralık 2026, yerel deneme).
**Alternatifler:** PostgreSQL'e geçmek: yapı aynı kalsaydı bütün metni okumak orada da yavaş olurdu. Hesaplanan sütun: denendi, SQLite onu dizinden okuyamadığı için sayım yine metne gidiyordu.
**Anahtar:** ws_liste, tetikleyici, kelime dizini, sayfa sayfa yükleme, 100.000 öneri

### Kimlik ve oturum
**Ne işe yarar:** Kullanıcı adı ve parola; parola PBKDF2 (Web Crypto, 100.000 tur) ile özetleniyor. Oturum çerezi HttpOnly + Secure + SameSite=Strict, belirteç veritabanında özetle. Demoda rol seçerek şifresiz giriş.
**Alternatifler:** bcrypt/argon2 (Workers'ta yerel destek yok). Kurumda Entra ID ile tek oturum eklenebilir; 1.2.0'da kişiler Microsoft 365'ten aktarılabiliyor.
**Anahtar:** PBKDF2 100.000 tur, HttpOnly Strict, demoda rol seçimi

### Bildirim: giden kutusu
**Nerede:** `lib/outbox.ts`, `lib/notify.ts`, `lib/mailer.ts`
**Ne işe yarar:** Bildirim önce giden kutusuna yazılır, sonra Microsoft Graph ya da web kancasıyla gönderilir; sağlayıcı çökse de kaybolmaz. Kişi "anında" ya da "günlük özet" seçer; gecikme e-postası günde bir.
**Anahtar:** outbox, Graph ya da webhook, anında ya da özet

### Yapay zekâ: MCP, varsayılan kapalı
**Ne işe yarar:** Beş salt okuma aracı (bekleyen işler, öneri detayı, benzer öneriler, gecikenler, kazanç özeti). Kararlar web'de kalır. Öneri içeriği hiçbir dış yapay zekâya gitmez; MCP yalnız kurumun kendi yapay zekâsına bağlanır. Tek paket: ayarla açılır, kurumda varsayılan kapalı, BT kilidi `IVME_EDITION=surec`.
**Anahtar:** salt okuma, kurumun kendi modeli, varsayılan kapalı, BT kilidi

### Mobil: PWA, mağaza yok
**Ne işe yarar:** Öneren çalışan telefondan web ile giriyor; `manifest.webmanifest` sayesinde ana ekrana eklenip tam ekran açılıyor. Fotoğraf yüklenirken küçültülüyor (11,8 MB → 407 KB).
**Alternatifler:** Mağaza uygulaması: dağıtım, onay ve iki platform bakımı; öneri formu için gereksiz.
**Ekran:** ivme/telefon-calisan.webp | Telefonda çalışan görünümü
**Anahtar:** telefonda web, manifest, fotoğraf küçültme, mağaza yok

## Kalite

### Ölçülmüş sayılar
**Ne işe yarar:** 55 test grubu, öneri başına ≈2,4 KB, demo ziyaretçi alanı ≈161 KB, erişilebilirlikte 734 kontrast ihlali → 0, Docker imajı VPS'te 54 sn indirme ve 45 sn'de sağlıklı.
1000 kişi demoda aynı anda: sunucu hatası 0. 10.000 öneride bir yorum 0,3 saniye.
**Dikkat:** 1000 kişi tek kurum alanındayken liste yenileme 16 saniyeye çıktı (hedef 1 saniye), yani geçmedi. Ölçümler yerelde, canlı sunucuda değil.
**Anahtar:** 55 test grubu, 734 → 0 kontrast, liste hedefi geçmedi

### Sınırlar ve sonraki adımlar
**Ne işe yarar:** Bin kişilik tek kurumda liste yavaş, sayfa dosyası büyük, içerik tarayıcıda çizildiği için arama motoru görünürlüğü zayıf, Cloudflare'in yurt dışında veri işlemesi kurumun KVKK kararı, KVKK şablonu hukukçu onayı bekliyor.
**Senaryo:** Bir holding İvme'yi 20.000 çalışanla kullanmak istiyor. Ne değişir? → Veri zaten öneri başına satırda. Ekler nesne depolamaya (R2/S3) taşınır, kimlik Entra ID ile tek oturum, kurum sunucusunda PostgreSQL, yük testi 1000+ eş zamanlı kullanıcıyla tekrarlanır, raporlar arka planda hazırlanır.
**Anahtar:** nesne depolama, SSO, PostgreSQL, yeniden yük testi

### Gerçek veriyle sınama
**Ne işe yarar:** Eski sistemlerin dökümünde tarih saatle gelir ("14.02.2023 13:45"); önceden her satır reddediliyordu, artık saat atılıp gün okunuyor. Belirsiz gün/ay İngilizcede tahmin edilmez.
**Dikkat:** Demodaki öneriler yayımlanmış ölçülerden hızlı ilerliyor: karar 8 gün (yayın ortancası 60), uygulama 32 gün (90). Mülakatta sorulursa bunu sen söyle.
**Sayılar:** demo karar ortancası 8 gün; yayın ortancası 60 gün; uygulama 32 ve 90 gün
**Anahtar:** tarih yazımı, döküm, öneri sistemi ölçüleri
