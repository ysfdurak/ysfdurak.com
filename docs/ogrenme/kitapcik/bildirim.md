# Bildirim el kitabı

Bir olay olduğunda (çağrı açıldı, öneri gecikti, sunucu düştü) doğru kişiye haber vermenin yolları. Her kanalın bir takası var: anındalık, güvenilirlik, gizlilik, kurulum zahmeti, maliyet. Kural: bildirim önce kayda yazılır, sonra gönderilir; gönderim başarısız olsa bile kayıt kaybolmaz.

## Sıfırdan: bildirim nasıl ulaşır?

### Çekme ve itme (pull ve push)
**Ne işe yarar:** Bir haberi kullanıcıya ulaştırmanın iki yolu var. **Çekme:** istemci belli aralıklarla "yeni bir şey var mı?" diye sorar (yoklama, polling); basit ama gecikmeli ve boşuna istek üretir. **İtme:** sunucu haber olunca kendisi gönderir; anında ama açık bir bağlantı ya da aracı bir servis (telefon bildirim sistemi, ntfy, e-posta) gerekir.
**Karşılaştırma:** Yoklama: 30 sn'de bir sor; kolay; gecikme ve boş yük
Açık bağlantı (WebSocket, SSE): sayfa açıkken anında; sayfa kapanınca biter
Aracı servis (Web Push, ntfy, e-posta): uygulama kapalıyken de ulaşır; servise bağımlı
**Anahtar:** çekme yoklama, itme anında, açık bağlantı, aracı servis

### Telefon bildirimleri neden aracı ister?
**Ne işe yarar:** Telefon pil için arka plandaki uygulamaların ağ bağlantısını kısar. Bu yüzden bütün bildirimler işletim sisteminin tek kanalından geçer: Android'de Firebase Cloud Messaging, iPhone'da Apple Push Notification service. Web Push da tarayıcı üreticisinin servisi üzerinden gelir. ntfy uygulaması da bu kanalları ya da kendi açık bağlantısını kullanır.
**Akış:** Senin sunucun olay görür → aracı servise mesaj gönderir (ntfy konusu, Web Push aboneliği) → aracı telefonun işletim sistemi kanalına iletir → telefon bildirimi gösterir → kullanıcı dokununca uygulama ya da adres açılır
**Anahtar:** işletim sistemi kanalı, FCM, APNs, aracı servis

### İyi bildirimin kuralları
**Ne işe yarar:** Çok bildirim gönderen uygulamanın bildirimleri kapatılır; sonra önemli olan da kaçar.
**Karşılaştırma:** Anında gönder: kullanıcının şimdi bir şey yapması gerekiyorsa; atama, kesinti
Toplu özet: bilgi içinse; günlük ya da haftalık e-posta
Hiç gönderme: kullanıcı ekrana bakınca zaten görecekse
**Dikkat:** Bildirim metni kilit ekranında görünür; kişisel ya da gizli bilgi yazma ("Yeni bir görev atandı" de, görevin ayrıntısını değil).
**Anahtar:** anında az, özet çok, kilit ekranı gizlilik

## Kanallar

### ntfy: telefona anında bildirim
**Nerede:** ntfy.sh (ya da kendi ntfy sunucun); telefonda ntfy uygulaması
**Ne işe yarar:** Bir "konu" adına HTTP POST atarsın, o konuya abone olan telefonlar anında bildirim alır. Hesap, anahtar, mağaza onayı gerekmez.
**Nasıl:**
```powershell
Invoke-RestMethod -Method Post -Uri https://ntfy.sh/nabiz-3f9c1a7e2b4d -Body "Sabah özeti: 3 açık arıza"
```
```bash
curl -d "Yedek tamamlandı" https://ntfy.sh/nabiz-3f9c1a7e2b4d
```
**Ne zaman:** Kişisel izleme, küçük ekip, hızlı kurulum.
**Senin projelerinde:** Nabız'ın sabah özeti (07:30) ve Diyalog bildirimleri ntfy'ye gidiyor; konu adı kurulumda `openssl rand -hex 8` ile rastgele üretiliyor. Ölçüm servisinde kurum kurulumu haberi için de seçenek.
**Dikkat:** ntfy.sh'de konu adını bilen herkes okuyabilir ve yazabilir: adı uzun ve tahmin edilemez tut, kişisel veri gönderme. Gizlilik gerekirse kendi ntfy sunucunu kur ve erişim denetimi aç.
**Alternatifler:** E-posta (kalıcı, aranabilir, ama yavaş ve gürültülü), Web Push (uygulamanın kendi bildirimi, kurulumu uzun), Teams/Slack (kurumun kanalı).
**Karşılaştırma:** ntfy: anında; kurulum dakikalar; konu adı bilen okur; kişisel izleme
E-posta: kalıcı ve aranır; yavaş; özet için iyi; SPF DKIM şart
Web Push: uygulamanın kendi bildirimi; izin ister; iOS'ta yalnız ana ekrandaki PWA
Teams ve Slack: ekip zaten orada; web kancası ya da Power Automate
**Anahtar:** konuya POST, abone telefon, hesapsız, konu adı gizli

### E-posta
**Nerede:** SMTP, Microsoft Graph, Cloudflare Email Service, SendGrid gibi servisler
**Ne işe yarar:** Herkeste var, kayıt kalır, aranabilir, ek taşır. Gönderim alan adı doğrulaması (SPF, DKIM, DMARC) olmadan istenmeyen kutusuna düşer.
**Ne zaman:** Resmî bildirim, günlük özet, dış kişilere ulaşmak.
**Senin projelerinde:** İvme Microsoft 365 (Graph) ya da web kancasıyla gönderiyor; kişi "anında" ya da "günlük özet" seçebiliyor, gecikme e-postası günde bir. Ölçüm servisi Cloudflare Email Service kullanabiliyor.
**Dikkat:** Her olayda e-posta atmak insanları e-postayı görmezden gelmeye iter: özetle ve kişiye seçenek ver.
**Anahtar:** kalıcı, SPF DKIM DMARC, günlük özet, gürültü

### Web Push
**Nerede:** Tarayıcının Push API'si, service worker, VAPID anahtarları
**Ne işe yarar:** Web uygulamasının kendi adına, sekme kapalıyken bile bildirim göstermesi. Kullanıcı izin verir; sunucu tarayıcının push servisine (Google, Apple, Mozilla) şifreli mesaj gönderir.
**Ne zaman:** Uygulamanın kendi bildirimi gerekiyorsa ve kullanıcıdan izin almak kabulse.
**Alternatifler:** ntfy (ayrı uygulama ama kurulumu dakikalar), e-posta.
**Dikkat:** İzni sayfa açılır açılmaz isteme; kullanıcı bir işin bildirimini istediği anda iste. iOS'ta yalnız ana ekrana eklenmiş PWA'da.
**Anahtar:** Push API, VAPID, izin, sekme kapalıyken

### Teams, Slack ve web kancası
**Nerede:** Kanalın "gelen web kancası" ya da Power Automate akışı
**Ne işe yarar:** Uygulama bir adrese POST atar, mesaj ekibin kanalına düşer. Kurumda insanlar zaten oradadır.
**Senin projelerinde:** İvme'nin e-posta ayarında web kancası seçeneği var; Emanet'in otomasyonunda Teams akışı var.
**Anahtar:** kanala POST, Power Automate, ekip zaten orada

### SMS ve sesli arama
**Nerede:** Twilio gibi servisler
**Ne işe yarar:** İnternetsiz telefonda bile ulaşır; acil durumda en güvenilir kanal.
**Dikkat:** Mesaj başı ücretli; kişisel veri (telefon numarası) tutar.
**Anahtar:** en güvenilir, ücretli, acil

## Tasarım

### Giden kutusu (outbox) deseni
**Nerede:** Uygulamanın veritabanı
**Ne işe yarar:** Bildirim aynı işlemde önce `outbox` tablosuna yazılır, ayrı bir iş sırayla gönderir, başarısızı yeniden dener. İş kaydı ile bildirim kaydı birlikte tutarlı olur; e-posta servisi çökse de hiçbir bildirim kaybolmaz.
**Senin projelerinde:** İvme: `lib/outbox.ts`, `lib/notify.ts`, `lib/mailer.ts`.
**Akış:** İş kaydı ve bildirim aynı işlemde yazılır → ayrı iş giden kutusunu okur → kanala gönderir (Graph, web kancası, ntfy) → başarısızsa bekleyip yeniden dener → gönderildi olarak işaretler
**Anahtar:** önce kayıt sonra gönderim, yeniden deneme, kayıp yok

### Kime, ne zaman, ne kadar?
**Nerede:** Ürün kararı
**Ne işe yarar:** Bildirim tasarımının soruları: Bu olayı bilmesi gereken tek kişi kim? Hemen mi gerekli, özet yeter mi? Kişi kapatabiliyor mu? Aynı şey üç kanaldan gelmiyor mu? Gece sessiz saat var mı?
**Senaryo:** Yönetici "çok bildirim geliyor, hiçbirine bakmıyorum" diyor. Ne yaparsın? → Olayları önem ve aciliyete göre ayır: acil olanlar anında (ör. gecikmiş onay), gerisi günlük tek özet; kişiye kanal ve sıklık tercihi ver; aynı konuda tekrarları birleştir.
**Anahtar:** tek doğru kişi, anında mı özet mi, tercih, birleştirme

### İzleme bildirimleri: kesinti ve tarama
**Nerede:** GitHub Actions + Issues
**Ne işe yarar:** Sistem kendi sağlığını izler, sorun olunca issue açar (GitHub issue bildirimi e-postayla gelir), düzelince kapatır.
**Senin projelerinde:** Sağlık kontrolü 10 dakikada bir; kesintide "🔴 Kesinti: <proje>" issue'su açılıyor, düzelince kapanıyor. Gece yük testi sonuçlarını sabah bir zamanlanmış görev okuyup eşik aşılırsa telefona mesaj gönderiyor.
**Anahtar:** issue aç kapat, kesinti, sabah özeti

## Derinlemesine

### Anlık bağlantı: WebSocket ve Server-Sent Events
**Ne işe yarar:** Sayfa açıkken sunucudan anında veri almak için bağlantı açık tutulur. Server-Sent Events (SSE) tek yönlüdür (sunucu → tarayıcı), sıradan HTTP üstünde çalışır, kopunca kendiliğinden yeniden bağlanır. WebSocket çift yönlüdür (sohbet, ortak düzenleme).
**Karşılaştırma:** Yoklama: her N saniyede istek; en basit; gecikmeli
SSE: sunucudan akış; HTTP ile uyumlu; pano, ilerleme çubuğu
WebSocket: iki yönlü; sohbet ve oyun; ters vekil ve Cloudflare'de ayar ister
**Dikkat:** Açık her bağlantı sunucuda bellek tutar; 1000 eş zamanlı kullanıcı 1000 açık bağlantı demektir. Yük testinde bu da ölçülür.
**Anahtar:** SSE tek yön, WebSocket çift yön, açık bağlantı bellek

### Teslimat garantisi ve tekrar
**Ne işe yarar:** Ağ bazen kopar: bildirim servisi cevap vermez ya da cevap gelmeden zaman aşımı olur. "En az bir kez" teslimatta mesaj tekrar denenir; aynı mesaj iki kez gidebilir. Bu yüzden her mesaja benzersiz kimlik verilir; alıcı aynı kimliği ikinci kez görürse atlar (idempotent).
**Akış:** Olay olur → giden kutusuna kimlikli kayıt → gönderici dener → başarılıysa "gönderildi" işaretle → başarısızsa bekleme süresini katlayarak (1, 2, 4, 8 dk) yeniden dene → belli sayıdan sonra "başarısız" ve uyarı
**Anahtar:** en az bir kez, benzersiz kimlik, katlanan bekleme, başarısız listesi

### Bildirim tercihleri ve abonelikten çıkma
**Ne işe yarar:** Kullanıcı hangi bildirimi hangi kanaldan alacağını seçebilmelidir; toplu e-postada tek tıkla abonelikten çıkma bağlantısı zorunluya yakın bir alışkanlıktır (büyük e-posta sağlayıcıları toplu gönderimde bunu ister). Ticari ileti göndermek ayrıca yasal izne bağlıdır (Türkiye'de İYS ve ETK düzenlemeleri); iş bildirimleri (görev atandı) bu kapsamda değildir.
**Anahtar:** kanal seçimi, tek tıkla çık, ticari ileti izni, iş bildirimi ayrı

## Bizde gerçekte ne var (Aralık 2026)

Depolardan okunan gerçek kullanım (7 Aralık 2026).

### ntfy: Diyalog ve Nabız
**Nerede:** `server/bildirim.js` · ortam değişkeni `BILDIRIM_URL`
**Ne işe yarar:** İki projede de aynı kalıp: `BILDIRIM_URL` adresine düz metin POST edilir. Adres ntfy.sh konusu olursa telefona anında bildirim gelir; düz metin kabul eden başka bir web kancası da olur. Değişken boşsa hiçbir şey gönderilmez.
**Senin projelerinde:** Nabız'da şefe sabah özeti bu yolla gider; boşsa özet yalnız ekranda görünür.
**Dikkat:** ntfy konusu herkese açık bir adrestir; konu adını tahmin edilemez yap ve bildirime kişisel veri koyma.
**Anahtar:** BILDIRIM_URL, düz metin POST, ntfy konusu, boşsa gönderilmez

### Server-Sent Events bizde ne için
**Nerede:** Sunucu projelerinde `/mcp` adresi (`accept: application/json, text/event-stream`)
**Ne işe yarar:** Projelerde görülen `text/event-stream` yanıtları kullanıcıya bildirim için değil; MCP'nin akış taşımasının (Streamable HTTP) parçası. Asistan uzun süren bir aracın ara sonuçlarını bu yolla alır.
**Senin projelerinde:** Pusula'daki uygulama içi bildirimler (ör. size atanan iş) `notificationRules` kurallarıyla üretilir ve sayfada gösterilir; telefona gitmez.
**Anahtar:** SSE = MCP taşıması, Streamable HTTP, uygulama içi bildirim, Web Push yok

