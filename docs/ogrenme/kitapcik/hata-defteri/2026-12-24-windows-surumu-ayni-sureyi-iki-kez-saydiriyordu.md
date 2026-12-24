<!-- bolum: Ürün ve iş mantığı -->
### Windows sürümü aynı süreyi iki kez saydırıyordu
**Etiket:** proje=video-zaman-etudu · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** video-zaman-etudu · `Desktop/MainWindow.Measure.cs` (24 Aralık 2026)
**Ne oldu:** Tarayıcı ölçülmüş kaydın içinden başlayınca uyarıyor; Windows sessizce ikinci kaydı ekliyordu. Kaydın başlangıç/bitişi de düzeltilemiyordu.
**Kök neden:** Kural tarayıcının kendi kodundaydı, ortak çekirdeğe ve ortak örnek dosyasına yazılmamıştı; fark README'de de yoktu.
**Nasıl yakalandı:** 24 Aralık 2026 denetimi, iki sürümün metin anahtarları karşılaştırılarak.
**Düzeltme:** Kurallar `Core/StudyRules.cs`'e alındı, Windows'a soru ve düzeltme alanları eklendi (2.7.5). *Yan kusur:** Eklenen iki alan alçak pencerede kayıt tablosunu sıfır satıra indirdi; bütün denetimler yeşildi, ekran görüntüsüne bakınca görüldü. Düzenleyiciye alan eklenince tablo yüksekliği denetlenir.
**Kural:** Bir sürüme eklenen ölçüm kuralı aynı işte ortak örnek dosyasına (Shared/) yazılır; öbür sürümde yoksa README farkına girer.
**Koruma:** video-zaman-etudu `Checks/V2Checks.cs` (RecordsShared), `Desktop/SelfTest.cs` (Overlap), `Web/tests/v2-ortak.test.mjs`
**Türdeş:** İki sürümün bütün metin anahtarları karşılaştırıldı; kalan işlev farkları README'ye yazıldı.
**Anahtar:** üst üste kayıt, çakışma, Windows, sürüm farkı, iki kez sayma
