# Uygulama mimarisi el kitabı

Mimari, "kod nerede çalışır, veri nerede durur, parçalar birbirine nasıl konuşur" sorularının cevabı. Bir mülakatçının ilk sorusu çoğunlukla budur: "Bunu nasıl kurdun, neden böyle?" Bu el kitabı seçenekleri yan yana koyar; her projede seçimin gerekçesi proje dosyalarında.

## Nerede çalışır?

### Statik site
**Nerede:** GitHub Pages, Cloudflare Pages/Workers statik dosyaları
**Ne işe yarar:** Sunucu yalnız dosya (HTML, JS, CSS) gönderir; bütün hesap ziyaretçinin tarayıcısında olur. Veri tarayıcıda (localStorage, IndexedDB) ya da dosya olarak indirilir.
**Ne zaman:** Hesap ve paylaşım gerekmiyorsa, veri kişiye özelse, "veri dışarı gitmez" sözü veriliyorsa.
**Alternatifler:** Sunuculu uygulama: ortak veri, giriş ve ekip çalışması gerekiyorsa. Statik seçenek bakım, maliyet ve güvenlik yüzeyi bakımından en hafifi.
**Senin projelerinde:** Kesit uygulamaları, Termin Olasılığı, Aday Atölyesi statik ya da tarayıcı ağırlıklı; Measure Sieve PBIX'i tarayıcıda açıyor, dosya sunucuya gitmiyor.
**Karşılaştırma:** Statik: tarayıcıda çalışır; veri cihazda; maliyet ve bakım yok (Kesit, Measure Sieve)
Workers: istek başına çalışır; D1 ve R2; yönetim yok (İvme, site)
VPS: sürekli çalışır; Docker, veritabanı, arka plan işi (Emanet, Pusula, Nabız)
Masaüstü: kurulur; yerel dosya ve Office; internetsiz (Zaman Etüdü, ShiftFlow)
**Anahtar:** tarayıcıda hesap, sunucu yalnız dosya, bakım yok, veri cihazda

### Sunucusuz (edge) uygulama: Cloudflare Workers
**Nerede:** Cloudflare Workers + D1/R2
**Ne işe yarar:** Kod Cloudflare'in dünya genelindeki makinelerinde, her istekte kısa süre çalışır. Sunucu yönetimi yok, ölçek kendiliğinden, kullanım kadar ödeme.
**Ne zaman:** İstek-cevap ağırlıklı, işlem kısa, veri tablo olarak D1'e sığıyorsa.
**Alternatifler:** VPS: uzun süren iş (model eğitimi), büyük bellek, Python kütüphaneleri, sürekli arka plan görevi gerekiyorsa. Workers'ta Python sınırlı, istek başına işlemci süresi kısıtlı.
**Senin projelerinde:** İvme ve ysfdurak.com Workers'ta; İvme'nin kurum kurulumu aynı kodu workerd ile Docker'da çalıştırıyor.
**Anahtar:** istek başına çalışır, yönetim yok, kısa işlem, D1

### Sunucu (VPS) uygulaması
**Nerede:** Docker kapları, Caddy arkasında
**Ne işe yarar:** Sürekli çalışan bir program: veritabanına bağlı, arka planda zamanlanmış iş yapabilir, istediğin dil ve kütüphaneyle.
**Ne zaman:** Kalıcı ortak veri, giriş, sürekli çalışan iş, ağır Python kütüphaneleri.
**Senin projelerinde:** Emanet (scikit-learn ile model eğitimi), Pusula, Nabız, Arıza Defteri, Zimmet, Diyalog.
**Anahtar:** sürekli çalışır, arka plan işi, tam kontrol, bakım sende

### Masaüstü uygulaması
**Nerede:** Windows (Electron, PySide6, .NET)
**Ne işe yarar:** Bilgisayara kurulur; yerel dosyalara, Excel'e, kameraya tam erişim, internetsiz çalışır.
**Ne zaman:** Büyük yerel dosyalar (video), Office otomasyonu, kurum ağında internetsiz kullanım.
**Alternatifler:** Tarayıcı uygulaması: kurulum yok, güncelleme anında; ama dosya ve donanım erişimi sınırlı.
**Senin projelerinde:** Video Zaman Etüdü ve Duruş'un Windows sürümleri, ShiftFlow (PySide6).
**Anahtar:** kurulur, yerel erişim, internetsiz, güncelleme dağıtımı

## Parçalar

### Ön yüz, arka yüz, API
**Nerede:** Her web uygulaması
**Ne işe yarar:** Ön yüz (frontend) tarayıcıda çalışan ekran; arka yüz (backend) sunucuda çalışan kurallar ve veri; API ikisinin konuştuğu kapı. Kural arka yüzde olmalı: ön yüzdeki denetim kullanıcıya kolaylık, arka yüzdeki denetim güvenlik.
**Senin projelerinde:** İvme'de bütün kurallar `lib/workflow.ts`'te sunucuda; ekran yalnız komut gönderiyor.
**Akış:** Ön yüz (tarayıcıda ekran) → API isteği (JSON) → arka yüz: kimlik, yetki, kural → veritabanı → cevap → ön yüz ekranı günceller
**Anahtar:** frontend, backend, API, kural sunucuda

### Çekirdek ve kabuk (ikili yapı)
**Nerede:** Proje mimarisi
**Ne işe yarar:** İş kuralları arayüzden bağımsız bir çekirdekte; web ekranı, MCP sunucusu, komut satırı aynı çekirdeği çağıran ince kabuklar. Kural bir kez yazılır, her kanalda aynı davranır ve tek yerde test edilir.
**Senin projelerinde:** Measure Sieve: `core.js` DOM'a, ağa, diske dokunmuyor; tarayıcı ve MCP sunucusu aynı çekirdeği kullanıyor. İvme: `canSee` web ve MCP'de aynı.
**Ağaç:** Çekirdek (iş kuralları, testli, arayüzden bağımsız)
- Web ekranı (insan)
- MCP sunucusu (yapay zekâ)
- Komut satırı ya da betik
- Kurum entegrasyonu (API, web kancası)
**Anahtar:** çekirdek, ince kabuk, kural bir kez, aynı test

### Tek parça (monolit) mi, mikroservis mi?
**Nerede:** Mimari karar
**Ne işe yarar:** Monolit tek uygulama, tek yayın; mikroservis her işin ayrı servis olması (ayrı yayın, ayrı ölçek). Mikroservis büyük ekip ve büyük ölçekte işe yarar; küçük ekipte ağ, izleme ve tutarlılık yükü getirir.
**Senin projelerinde:** Her proje kendi içinde monolit; Nabız Analiz gibi yalnız farklı dil (Python) gerektiren parça ayrı servis.
**Karşılaştırma:** Monolit: tek kod, tek yayın; küçük ekipte hızlı; bir parça bütün uygulamayı etkileyebilir
Mikroservis: her iş ayrı servis; ayrı ölçek ve yayın; ağ, izleme ve tutarlılık yükü
Modüler monolit: tek yayın ama iç sınırları belli modüller; çoğu ürün için orta yol
**Anahtar:** monolit tek yayın, mikroservis ayrı ölçek, küçük ekipte monolit

### Çatı (framework) seçimi
**Nerede:** Projenin başı
**Ne işe yarar:** Çatı hazır iskelet verir: yönlendirme, ekran parçaları, veri çağırma. Next.js/React büyük arayüzler, Astro içerik siteleri, FastAPI Python servisleri, düz JavaScript küçük araçlar için.
**Alternatifler:** Çatısız (vanilla) JS: bağımlılık yok, bakım az, küçük araçta hızlı; büyük ekranlarda kod dağılır. Ağır çatı: büyük uygulamada düzen, küçük araçta gereksiz yük.
**Senin projelerinde:** İvme Next.js uyumlu vinext ile Workers'ta; ysfdurak.com Astro; Emanet FastAPI + düz JS; Kesit ve Ünite Atölyesi tek dosya düz JS.
**Anahtar:** iskelet, Next.js React, Astro içerik, FastAPI, vanilla küçük iş

### Çok kiracılı yapı ve ziyaretçi demosu
**Nerede:** Veri modeli
**Ne işe yarar:** Aynı uygulamada birden çok kurum ya da ziyaretçinin verisi birbirinden ayrı durur. Ayrım her sorguda kiracı kimliğiyle yapılır; tek bir unutulmuş süzgeç veri sızıntısıdır.
**Senin projelerinde:** Canlı demolarda her ziyaretçiye çerezle ayrı alan (İvme `v:<uuid>`), gece temizliği; kurum kurulumunda tek kurum.
**Anahtar:** kiracı kimliği, her sorguda süzgeç, ayrı alan

### Kurum kurulumu (on-premise) ve tek paket
**Nerede:** Kurulum kiti, Releases
**Ne işe yarar:** Aynı ürünün kurumun kendi sunucusunda çalışması. Ayarlar ortam değişkeniyle, özellikler (yapay zekâ gibi) bir ayarla açılıp kapanır; ayrı sürümler bakımı ikiye katlar.
**Senin projelerinde:** İvme tek paket: MCP kodu var ama varsayılan kapalı; kurum isterse BT kilidiyle hiç açılamaz.
**Anahtar:** kurumun sunucusu, ayarla aç kapat, ayrı sürüm yok

### Ölçek: dikey ve yatay
**Nerede:** Kapasite planı
**Ne işe yarar:** Dikey: daha güçlü makine (basit, sınırı var). Yatay: daha çok makine (sınırsız ama uygulama durumsuz olmalı, veritabanı ortak). Önce ölç: darboğaz işlemci mi, bellek mi, veritabanı mı, ağ mı?
**Senin projelerinde:** Tek VPS, dikey ölçek; gece yük testi 1000 eş zamanlı kullanıcıyla ve komşu projeler açıkken ölçüyor.
**Anahtar:** dikey güçlü makine, yatay çok makine, durumsuz, önce ölç

### Önbellek (cache)
**Nerede:** Tarayıcı, CDN (Cloudflare), uygulama belleği
**Ne işe yarar:** Sık istenen ve az değişen cevabı yeniden hesaplamamak. En zor kısmı ne zaman boşaltılacağı.
**Dikkat:** Kişisel veri içeren cevap önbelleğe alınmaz (`Cache-Control: no-store`); yeni yayından sonra eski JS dosyası önbellekte kalmasın diye dosya adına sürüm ya da özet eklenir.
**Senin projelerinde:** Emanet modeli verinin parmak izini önbellek anahtarı yapıyor: veri değişmedikçe yeniden eğitmiyor.
**Anahtar:** az değişen, no-store kişisel, sürümlü dosya adı, parmak izi
