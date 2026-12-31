# Video İş Etüdü proje dosyası

Video İş Etüdü (eski adı Video Zaman Etüdü) videodaki iş adımlarını ölçer, standart süreyi hesaplar ve sonucu Excel'e yazar. Tarayıcı ve Windows sürümü vardır; ikisi aynı hesabı yapar. Kaynaklar: video-zaman-etudu `docs/PROJE.md`, `docs/MULAKAT.md`, `RELEASE_NOTES.md`.


## Bir bakışta

### Video İş Etüdü tek ekranda
**Nerede:** zaman-etudu.ysfdurak.com → Hazır sonucu gör → 3 Ölçüm
**Ne işe yarar:** Solda video, sağda adım düğmeleri. Başla dersin, adım bitince Ölç'e basarsın; süre yazılır ve sıradaki adıma geçilir. Zaman çizgisinde hangi aralığın hangi adıma ait olduğu renkle görünür.
**Ekran:** zaman-etudu/olcum.webp | Ölçüm ekranı: video, renkli zaman çizgisi ve adım düğmeleri
**Sayılar:** Sürüm = 2 (tarayıcı ve Windows); Tarayıcı testi = 319; Ortak hesap örneği = 61; Paket senaryosu = 86
**Anahtar:** video, Başla, Ölç, adım düğmesi

## Ürün

### Hangi sorunu çözüyor?
**Ne işe yarar:** Kronometreyle ölçerken kaçırdığın adım geri gelmez. Videoda aynı anı yeniden izlersin, ikinci bir kişi aynı görüntüyü ölçebilir. Süreler Excel'e elle taşınmaz.
**Alternatifler:** Kronometre ve kâğıt (hızlı başlar, kontrol edilemez), video oynatıcıyla Excel (her süreyi elle yazarsın), ücretli etüt programları (lisans ve kurulum ister).
**Anahtar:** yeniden izleme, ikinci göz, elle taşıma yok

### Kimin için ve akış
**Ne işe yarar:** İş etüdü yapan mühendis ve süreç geliştirmeci için. Sekmeler işin sırasını izler.
**Akış:** Etüdü aç → adımları ve bitiş anlarını yaz → videoyu ölç → tempo ve toleransı gir → sonuca bak → Excel ya da PDF al → iyileştir → yeniden ölç
**Ekran:** zaman-etudu/acilis.webp | Açılış: hazır sonucu gör ya da kendi videonu ölç
**Anahtar:** beş sekme, hazır sonuç, önce ve sonra

### Bitiş anını neden yazıyoruz?
**Ne işe yarar:** "Etiketi hazırla" ne zaman biter? Biri etiketi eline alınca, öteki pakete değince durursa iki farklı süre çıkar. Tanım sekmesinde her adımın bitiş anı yazılır: "eller etiketle pakete inince biter".
**Ekran:** zaman-etudu/tanim.webp | Tanım: adımlar, sınıfları ve bitiş anları
**Senaryo:** İki kişi aynı videoyu ölçtü, bir adımda %30 fark çıktı. Kim yanlış? → Önce kişiye değil tanıma bak. Bitiş anı yazılı mı, ikisi aynı kareyi mi anlıyor? Tarayıcı sürümündeki iki gözlemci karşılaştırması farkın hangi adımda olduğunu ve o adımın tanımını gösterir.
**Anahtar:** bitiş anı, ortak tanım, iki gözlemci

## Çalışma mantığı

### Süre nereden okunur?
**Ne işe yarar:** Duvar saatinden değil, videonun kendi zamanından. Videoyu durdursan da yarı hızda oynatsan da süre bozulmaz.
**Anahtar:** video zamanı, yavaş oynatma, duraklatma

### Standart süre
**Nerede:** 4 Analiz → Özet
**Ne işe yarar:** Ölçülen süre tempoyla düzeltilir: normal süre. Üstüne dinlenme ve gecikme payı eklenir: standart süre. Beklemeye tempo ve pay, makineye dinlenme payı eklenmez; arada bir yapılan iş çevrimlere bölünür. Hazır örnekte çevrim başına 9,258 saniye çıkar.
**Senaryo:** Operatör çok hızlı çalışıyordu, ölçtüğün süreyi aynen hedef yapar mısın? → Hayır. Tempoyu %100'ün üstünde girersin, normal süre uzar. Yoksa ortalama hızdaki çalışan hedefi hiç tutamaz.
**Ekran:** zaman-etudu/analiz.webp | Analiz: standart süre, kapasite ve hangi adımın kaç ölçüm daha istediği
**Anahtar:** tempo, normal süre, tolerans, standart süre

### Kaç ölçüm yeter?
**Ne işe yarar:** Süreler birbirine yakınsa az ölçüm yeter, dağınıksa çok gerekir. Program her adım için gereken sayıyı yazar. Hazır örnekte iki çevrim var ve dört adımın hiçbiri yeterli değil; ekran bunu gizlemez.
**Alternatifler:** Süreye göre hazır tablo (General Electric). O da yanında gösterilir ama kararı verinin dağılımı verir.
**Anahtar:** dağılım, güven, ön sonuç

### Kayıp mı, hata mı?
**Ne işe yarar:** Forklift beklemek kayıptır: standart süreye girmez ama israf olarak görünür. Yanlış tuşa basmak hatadır: hiçbir hesaba girmez, yalnız listede kalır.
**Anahtar:** kayıp israfta sayılır, hata sayılmaz

### Hat dengeleme
**Nerede:** 5 İyileştirme → Hat dengeleme
**Ne işe yarar:** Adımları istasyonlara dağıtır, en yüklü istasyonu gösterir. Makine süresi operatör yüküne yazılmaz: presin 40 saniyesi için ikinci operatör işe yaramaz.
**Ekran:** zaman-etudu/hat-dengeleme.webp | Hat dengeleme: istasyon yükleri, darboğaz ve denge verimi
**Anahtar:** istasyon yükü, takt, makine ayrı

## Mimari ve teknoloji

### Neden iki sürüm?
**Ne işe yarar:** Tarayıcı sürümü kurulumsuz açılır. Windows sürümü internetsiz bilgisayarda çalışır ve kayıtları tek dosyada tutar. Bir etüt birinde başlar, ötekinde açılır. Üst üste gelen kayıtta iki sürüm de sorar; başlangıç ve bitiş iki sürümde de düzeltilir (Windows 2.7.5).
**Alternatifler:** Tek sürüm: ya kurulum izni gerekirdi ya da çevrimdışı kullanım zayıf kalırdı.
**Dikkat:** Hesap kuralı iki dilde yazılıdır. Değişiklik iki yerde yapılır; ortak örnekler farkı yakalar.
**Anahtar:** kurulumsuz, internetsiz, ortak dosya biçimi

### İki sürüm aynı sonucu nasıl veriyor?
**Ne işe yarar:** Aynı ürünü iki tartıda tartmak gibi: 61 örnek etüt iki tarafta da hesaplanır, sonuçlar karşılaştırılır. Biri saparsa gönderim durur.
**Anahtar:** ortak örnek, eşdeğerlik testi

### Video neden bilgisayardan çıkmıyor?
**Ne işe yarar:** Video çalışanı gösterir. Program videoyu yüklemez, etüt dosyasına da koymaz. Paylaşırken yalnız süreler, adımlar ve video dosyasının adı gider.
**Alternatifler:** Videoyu sunucuda saklamak ortak çalışmayı kolaylaştırırdı; ama kim izleyebilir, ne zaman silinir soruları doğardı.
**Anahtar:** yerelde kalır, dosyada video yok

## Ürün kararları

### Onaylı etüt değişirse
**Ne işe yarar:** Onaylı etüt kilitlenmez. Süreyi değiştiren ilk işlemde bir kez sorulur; evet dersen onay kalkar, kimin onayladığı ve neden kalktığı nota yazılır.
**Alternatifler:** Tam kilit (küçük düzeltmede akışı keser), yalnız not düşmek (onaylı rapordaki sayı ekrandakinden ayrılır).
**Anahtar:** soruyla onay kaldırma, iz kalır

### Yedek ve dolu depo
**Ne işe yarar:** Etütler tarayıcıda durur; tarayıcı verisi silinirse gider. Tümünü yedekle hepsini tek dosyaya alır. Tarayıcının yeri dolarsa program bunu söyler ve yedek almayı önerir.
**Senaryo:** "Kayıt saklanamadı: yer dolu" yazısını gördün. İlk ne yaparsın? → Şimdi yedek al'a basarsın; yedekte ekrandaki son hâl de vardır. Sonra eski etütleri silip yer açarsın. Sayfayı önce kapatırsan son değişiklik gider.
**Dikkat:** Bir zamanlar 1.001 etütlük yedek alınıyor ama açılmıyordu. Bugün alırken ve açarken sınır aynı: 10.000.
**Anahtar:** tarayıcıda durur, düzenli yedek, önce yedek sonra silme

## Kalite

### Hesap neye göre doğru?
**Ne işe yarar:** Kitaptaki çözümlü örnekle karşılaştırıldı: Heizer ve Render'ın etüdü 15,36 ve 18,07 dakika, program da aynısını buldu. İstatistik değerleri basılı tablolarla sınanır.
**Anahtar:** kitap örneği, basılı tablo

### Sınırlar
**Ne işe yarar:** Bir iş etüdü uzmanı yöntemi henüz incelemedi. Aynı videoyu iki kişinin bağımsız ölçtüğü bir deneme yapılmadı. Birlikte düzenleme yok; paylaşım dosyayladır.
**Dikkat:** Çekimden önce çalışanı bilgilendir. Sonuç kişiyi değerlendirmek için değil, işi düzeltmek içindir.
**Anahtar:** uzman incelemesi bekliyor, tek kullanıcı, çekim öncesi bilgilendirme
