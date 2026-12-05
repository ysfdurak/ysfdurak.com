# Testler kitapçığı

Bir projenin çalıştığını nereden biliyorsun? Birim testleri kodu, duman testi kurulumu, Playwright ekranları, yük testi kapasiteyi, istemci performansı hızı, sağlık kontrolü canlıyı denetler. Her biri farklı bir soruya cevap verir. Kaynaklar: ysfdurak.com `.github/workflows/`, `sablonlar/kurum-paketi/yuk/ortak/calistir.sh`, proje depolarının `tests/` klasörleri ve proje rehberleri.

## Kod testleri

### Birim testi
**Nerede:** Emanet `python -m pytest -q`; Measure Sieve `cd mcp && npm test`; İvme `./scripts/test.sh`
**Ne işe yarar:** Küçük bir parçayı (bir işlevi) bilinen girdilerle çalıştırıp beklenen sonucu karşılaştırır. Hata kodu değişikliğinden hemen sonra yakalanır.
**Senin projelerinde:** Measure Sieve'de `tests/explain.test.mjs` 20 ölçülük doğruluk setiyle DAX açıklayıcısını sınar. İvme'de `tests/anonimlik.test.ts` anonim önerenin adının hiçbir yerde görünmediğini denetler.
**Anahtar:** işlev, beklenen sonuç, pytest, npm test

### CI: her PR'da testler
**Nerede:** `.github/workflows/test.yml`; PR sayfasındaki Checks
**Ne işe yarar:** Her gönderimde testler GitHub'ın makinesinde temiz ortamda koşar; kırmızıysa birleştirme yapılmaz.
**Senin projelerinde:** İvme'nin test iş akışı: `pnpm install --frozen-lockfile`, `./scripts/test.sh`, soru bankası kaynak denetimi, Docker imajı ve duman testi.
**Senaryo:** Testler bilgisayarında geçiyor ama CI'da düşüyor. İlk neye bakarsın? → İki ortamın farkına: kilit dosyası güncel mi (frozen-lockfile), ortam değişkeni ve sürümler (Node, Python) aynı mı, test bir yerel dosyaya mı dayanıyor. CI'ın günlüğünde ilk kırmızı satırı oku.
**Anahtar:** temiz ortam, Checks, frozen-lockfile, ilk kırmızı satır

### Duman testi (smoke test)
**Nerede:** İvme `bash kurulum/duman-testi.sh ivme:deneme`
**Ne işe yarar:** Her ayrıntıyı değil, "açılıyor mu, ana yol çalışıyor mu" sorusunu sınar. Kurulum paketi için: imaj kurulur, kap açılır, sağlık ucu ve ilk açılış denetlenir.
**Senin projelerinde:** İvme'nin kurum ilk açılışı testi: yalnız yönetici var; öneri, kişi, bölüm, destek birimi ve atama yok; ilk öneri 0001 numarasını alıyor.
**Anahtar:** açılıyor mu, kurulum paketi, ilk açılış

### Doğruluk ölçümü (model başarısı)
**Nerede:** Emanet `ogrenme.degerlendir`; Hâkimiyet belgesindeki tablolar
**Ne işe yarar:** Öğrenen bir modelin ne kadar doğru tahmin ettiğini ölçer. Zaman bazlı değerlendirme: model yalnız bugünden önceki çağrılarla eğitilir, sonrakiler üzerinde sınanır; geleceği görerek kendini kandırmaz.
**Senin projelerinde:** Emanet'in konu ve kişi önerisi başarı oranları üç farklı tarihte yeniden ölçüldü ve aynı çıktı; belgeler bu ölçülen değerlerle güncellendi.
**Anahtar:** zaman bazlı, geleceği görmez, yeniden ölçüm

## Ekran ve kapasite

### Playwright: tarayıcıyı programla gezmek
**Nerede:** Python ya da Node betikleri; ysfdurak.com `araclar/guvenlik/zehir_gezgin.py`
**Ne işe yarar:** Gerçek bir tarayıcıyı (Chromium) açıp tıklar, yazar, ekran görüntüsü alır. Kullanıcı gibi gezen testler ve otomatik denetimler için.
**Senin projelerinde:** Zehir gezgini tarayıcı kaydındaki her metne betikli değer koyup uygulamayı gezer; "tetiklenen yok" çıkmalı. Yük testinin ilk katmanı da Playwright'la gerçek tarayıcıları rol senaryolarıyla gezdiriyor.
**Anahtar:** Chromium, tıkla, ekran görüntüsü, zehir gezgini

### Yük testi: 1000 gerçekçi kullanıcı
**Nerede:** ysfdurak.com → Actions → ortak-yuk-testi (her gece 03:17); `HEDEF=<proje> KULLANICI=1000 bash calistir.sh`
**Ne işe yarar:** İki katman: önce 12 gerçek tarayıcı rol senaryolarıyla gezip trafiği HAR dosyasına kaydeder; sonra bu kayıtlar 1000 sanal kullanıcıya dağıtılıp gerçek düşünme süreleriyle oynatılır. Kullanıcılar 300 saniyeye yayılarak gelir (vardiya başı yığılması). Komşu kipinde VPS'teki diğer projeler de aynı anda yüklenir.
**Senin projelerinde:** Kapların işlemci ve bellek kullanımı 5 saniyede bir kaydedilip özet yazılıyor. GitHub'ın makinesi 4 çekirdek, VPS 6 çekirdek olduğu için sonuçlar VPS'e göre kötümser.
**Senaryo:** Yük testinde tek başına hedef sorunsuz, komşu kipinde yanıt süreleri iki katına çıkıyor. Ne anlama gelir? → Proje kendi başına yetiyor ama ortak sunucuda kaynak paylaşımı (işlemci, ortak PostgreSQL) darboğaz. Hangi kabın tepeye vurduğuna bak: bellek sınırı mı, veritabanı bağlantısı mı, işlemci mi.
**Anahtar:** HAR, 1000 kullanıcı, yayılma, komşu kipi

### İstemci performansı (Lighthouse)
**Nerede:** ysfdurak.com → Actions → istemci-performans; `araclar/istemci/siteler.json`
**Ne işe yarar:** Sayfanın kullanıcının tarayıcısında ne kadar hızlı açıldığını ölçer (yüklenme, etkileşime hazır olma, kayma). Site başına 3 ölçüm alınır.
**Senin projelerinde:** Statik ve Worker sitelerinin yük testi budur; sunucu yükü olmayan sitede darboğaz kullanıcının tarayıcısıdır. Yeni her site `siteler.json`'a eklenir.
**Anahtar:** Lighthouse, 3 ölçüm, siteler.json

### Sağlık kontrolü ve kesinti izleme
**Nerede:** ysfdurak.com → Actions → Sağlık kontrolü (10 dakikada bir)
**Ne işe yarar:** Canlı adresleri yoklar; düşen proje olursa haber verir. Test değil, canlı ortamın nöbetçisi.
**Senin projelerinde:** `scripts/saglik-kontrolu.mjs` çalışıyor; Cloudflare derleme bildirimi de kırmızı derlemede `derleme` issue'su açıyor.
**Anahtar:** 10 dakika, canlı, derleme issue

### Kaynak denetimi (soru bankaları)
**Nerede:** `node tools/ogrenme-kontrol.mjs`; her depodaki test iş akışı
**Ne işe yarar:** Hâkimiyet sorularındaki her kaynak alıntısının belirtilen dosyada aynen geçip geçmediğine bakar. Kod ya da belge değişip soru eskirse CI kırmızıya döner.
**Senin projelerinde:** Projeler kitabındaki her soru, kart ve dosya eşleştirmesi bu denetimden geçiyor.
**Anahtar:** alıntı aynen, eskiyen soru, CI kırmızı

### Örneklem testi
**Nerede:** Proje rehberlerinin test tabloları
**Ne işe yarar:** Her değişiklikte baştan sona tüm senaryoları tekrarlamak yerine riskli noktalardan seçilmiş kısa bir örneklem denenir; otomatik testler geri kalanı korur.
**Senin projelerinde:** İvme rehberinde ilk örneklem testi 27/27 geçti; Measure Sieve rehberinde sürüm tablosu (`npm test` 35/35) aynı mantıkla tutuluyor.
**Anahtar:** seçilmiş örnek, riskli nokta, tablo
