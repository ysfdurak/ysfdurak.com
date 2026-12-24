# Kesit Python proje dosyası

Kesit Python, tarayıcıda gerçek Python çalıştırarak öğreten Türkçe bir eğitim. Kod yazarsın, testler sonucu anında söyler. Kaynaklar: kesit-python `kaynak` dalı `docs/PROJE.md`, `NASIL.md`, `kaynak/pyworker.js`.


## Bir bakışta

### Kesit Python tek ekranda
**Nerede:** https://kesit.ysfdurak.com/python/
**Ne işe yarar:** Ana sayfa seviyeni sorar ve nereden başlayacağını söyler: hiç bilmiyorum, biraz biliyorum, işim için lazım.
**Ekran:** kesit-python/ana.webp | Ana sayfa: üç başlangıç seçeneği ve günlük hedef
**Sayılar:** Ders = 159; Alıştırma = 3.288 (1.975'i kod görevi); Pratik = 562; Arena problemi = 250; Veri seti = 8
**Anahtar:** tarayıcıda Python, kurulum yok, otomatik test

## Ürün

### Hangi sorunu çözüyor?
**Ne işe yarar:** Python'a başlayan kişi ilk gününü kurulum hatalarıyla geçirir. Burada adresi açar, ilk satırını birkaç dakikada çalıştırır. Gördüğü hata, işyerinde göreceği hatanın aynısıdır.
**Anahtar:** kurulum derdi, gerçek hata iletisi, ilk satır

### Öğrenme yolu
**Ne işe yarar:** Hedefini seçersin: veri analisti, otomasyon, web, yapay zekâ gibi 11 yol. Her yolda ön koşul, sınav, o role süzülmüş mülakat soruları ve portföy önerisi var.
**Akış:** Hedef seç → ön koşul → ders → alıştırma → yol sınavı → portföy projesi
**Ekran:** kesit-python/yol.webp | Veri Analisti yolu: süre, ön koşul, sınav ve mülakat soruları
**Anahtar:** 11 yol, ön koşul, yol sınavı

### Bir görev neye benziyor?
**Ne işe yarar:** Solda görev, sağda editör. "Kontrol et" kodu çalıştırır ve testleri dener. İpucu, örnek çözüm ve Sıfırla düğmesi yanındadır.
**Ekran:** kesit-python/gorev.webp | Kod görevi: farklı yoldan çözülmüş ama testleri geçen cevap
**Anahtar:** editör, Kontrol et, ipucu, örnek çözüm

### Çalışmayanı söylemek
**Ne işe yarar:** Web sunucusu, Docker ya da bulut tarayıcıda çalışmaz. Görevin üstünde bu yazar: "Gerçek Python", "Benzetim" ya da "Kendi bilgisayarında".
**Senaryo:** Öğrenci FastAPI dersini bitirdi, "gerçek sunucu yazdım" diyebilir mi? → Benzetim görevinde aynı mantığı Python'da kurdu. Gerçeği için "Kendi bilgisayarında" görevini yapması gerekir; etiket bunu açık söyler.
**Anahtar:** gerçek, benzetim, kendi bilgisayarında

### Veri setleri ve Arena
**Ne işe yarar:** `import veri` yazınca hayali şirketlerin tabloları gelir. Banka, İK, teslimat, havayolu ve bisiklet verisi Kesit SQL'dekiyle aynıdır; iki dilde aynı soruyu çözebilirsin. Arena, iş görüşmesi tarzı 250 problem sunar.
**Ekran:** kesit-python/veri-setleri.webp | Sekiz veri seti, tablo ve satır sayılarıyla
kesit-python/arena.webp | Python Arena: zorluk ve konu süzgeci, günün sorusu
**Anahtar:** import veri, ortak veri, Arena

## Çalışma mantığı

### Python tarayıcıda nasıl çalışıyor?
**Nerede:** `kaynak/pyworker.js`
**Ne işe yarar:** Pyodide, gerçek Python'ın tarayıcı için derlenmiş hâlidir. İlk çalıştırmada iner, sonra önbellekte kalır. pandas ve scikit-learn gibi kütüphaneler gerektikçe gelir.
**Alternatifler:** Hafif taklitler (Skulpt, Brython): hızlı açılır ama pandas yok. Sunucuda çalıştırmak: yabancı kodu çalıştırmak güvenlik işi ve para ister.
**Anahtar:** Pyodide, WebAssembly, gerektikçe inen paket

### Sonsuz döngü neden sayfayı dondurmuyor?
**Nerede:** `kaynak/engine.js` › `halt`
**Ne işe yarar:** Kod ayrı bir iş parçacığında çalışır. Sayfayı ofis, onu üretim hattı gibi düşün: hat takılınca ofis çalışır, hattı kapatıp yenisini açarsın. 60 saniyede ya da Durdur'a basınca olan budur.
**Senaryo:** Paketler 90 saniyede indi, kod 2 saniye sürdü. Süre sınırına takılır mı? → Hayır. Sayaç indirmede değil, kod gerçekten başlayınca kurulur.
**Anahtar:** Web Worker, 60 saniye, Durdur

### Testler cevabı nasıl ölçüyor?
**Ne işe yarar:** Kodun çalışır, ardından testler aynı ortamda fonksiyonunu çağırır, değişkenlerine bakar. Kodun nasıl yazıldığı değil ne ürettiği önemlidir.
**Akış:** Kodu yaz → Kontrol et → kod çalışır → eksik hazır import tamamlanır → testler çalışır → sonuç ya da açıklama
**Anahtar:** assert, aynı ortam, sonuç ölçümü

### Farklı yoldan çözen haksız yere düşmesin
**Nerede:** `kaynak/pyworker.js` › `_pp_hazir_import`
**Ne işe yarar:** Test, hazır koddaki `Path` adını kullanıyordu. O satırı silip işi `os.path` ile çözen öğrenci, kodu doğru olduğu hâlde `NameError` alıyordu. Artık testin istediği eksik ad kendiliğinden tamamlanır.
**Senaryo:** Öğrenci `Path` kullandı ama import etmeyi unuttu. Kod geçer mi? → Geçmez. Ad kendi kodunda geçiyorsa tamamlanmaz; gerçek hatasını görür.
**Dikkat:** Testi hazır koddaki import'a bağlı 409 görev var; kural hepsini tek yerden kapsar.
**Anahtar:** hazır import, NameError, tek yerde kural

### "Yazdır" diyen görev gerçekten yazdırmalı
**Ne işe yarar:** Üç başlangıç görevinde `print` yazmayan da geçiyordu. Test artık ekrana yazılanı görür. `print(toplam)` da `print("Toplam:", toplam)` da kabul edilir; yalnız sayının ekranda olması aranır.
**Alternatifler:** Beklenen çıktıyı birebir istemek: başka cümleyle yazdıran doğru cevabı reddederdi.
**Ekran:** kesit-python/test-iletisi.webp | Toplamı hesaplayıp yazdırmayan cevap ve gelen açıklama
**Anahtar:** ekran çıktısı, serbest yazılış, açık ileti

## Mimari ve teknoloji

### Açılışı küçültmek
**Nerede:** `tools/govde.cjs`
**Ne işe yarar:** Önceden bütün dersler açılışta iniyordu (12,1 MB). Şimdi yalnız ders listesi iner (2,1 MB); ders açılınca o bölümün dosyası gelir.
**Alternatifler:** Seviye başına üç dosya: biri çok büyük kalıyordu. Ders başına bir dosya: yüz elliden çok küçük istek.
**Sayılar:** Açılış = 2,1 MB (önce 12,1 MB); Sıkıştırılmış = 0,6 MB (önce 3,5 MB); Ders dosyası = 29
**Anahtar:** geç yükleme, 29 dosya, ders listesi

### Motor sürümü neden yükseltilmedi?
**Ne işe yarar:** Motor Pyodide 0.27.8 (Python 3.12, pandas 2.2). İçerik yeni pandas 3 ile bilgisayarda denendi, çıktılar aynı çıktı; yani yükseltmek zorunlu değil. Yükseltilirse bütün görevler yeni motorla baştan denenmeli.
**Alternatifler:** Hemen yükseltmek: yeni özellik gelir ama binlerce görevin yeniden denetimi gerekir.
**Senaryo:** Öğrenci bilgisayarında daha yeni Python kullanıyor, farklı sonuç alır mı? → Ders örneklerinde fark çıkmadı. Yalnız yeni sürüme özgü yazım tarayıcıda çalışmaz; ders bunu ayrıca söyler.
**Anahtar:** sabit sürüm, pandas denetimi, yükseltme bedeli

### İki dallı yayın
**Ne işe yarar:** Düzenleme `kaynak` dalında yapılır. `build.py` parçaları birleştirir, `ghpack.py` yayın paketini üretir, paket `main` dalına alınır.
**Dikkat:** Kökteki dosyalar üretilmiştir. Elle düzeltirsen bir sonraki derlemede kaybolur.
**Anahtar:** build.py, ghpack.py, üretilen dosya

## Ürün kararları

### Hesap, gizlilik ve kurum kullanımı
**Ne işe yarar:** Hesap yok, ilerleme tarayıcıda kalır; 30 gündür yedek almadıysan uygulama hatırlatır. İnterneti kapalı kurum için motoru da içeren ayrı paket hazırlanır.
**Alternatifler:** Hesaplı ilerleme: cihazlar eşitlenir ama sunucu, parola ve KVKK işi gelir.
**Anahtar:** localStorage, kurum paketi, kapalı ağ

### Tekrar bölümü
**Ne işe yarar:** Çözdüğün görev 1, 3, 7, 16 ve 35 gün sonra yeniden gelir; yanlış yaparsan ertesi güne döner. Yalnız yanlışı sormak yetmez: unutulan çoğu zaman bir kez doğru yapılmış olandır.
**Dikkat:** Eskiden çözdüklerin günde 10'ar sıraya girer. "Kendi bilgisayarında yap" görevleri denetlenemediği için tekrara girmez.
**Anahtar:** aralıklı tekrar, 1-3-7-16-35 gün, yedek hatırlatması

## Kalite

### Testler
**Ne işe yarar:** Her görevin örnek çözümü gerçek Python'da çalıştırılır; hazır kodun tek başına geçmediği de denenir. Şıkların biçiminden cevabın anlaşılmadığı ölçülür.
**Sayılar:** Tam denetim = 4.866 geçti, 0 kaldı (22 Kasım 2026); Konuyu bilmeyen çözücü = %28 (şans %25)
**Dikkat:** Bütün çözümler her içerik değişikliğinde CI'da gerçek Python'la koşar; tarayıcı motorunda yalnız arena koşar, ötekiler elle.
**Anahtar:** örnek çözüm denetimi, kör çözücü, CI'da içerik denetimi

### Sınırlar
**Ne işe yarar:** `input()` girdileri önceden verilir. Gerçek iş parçacığı ve ağ bağlantısı yok. Metni sınırı açıkça söyleyen 186 göreve sınır testi eklendi: "500 ve üzeri" derken `> 500` yazan kod artık geçmez. Metni sınırı söylemeyen görevlerde sınır sınanmaz.
**Anahtar:** önceden girdi, ağ yok, sınır testi
