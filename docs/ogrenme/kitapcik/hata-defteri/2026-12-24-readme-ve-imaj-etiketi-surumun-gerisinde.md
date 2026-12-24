<!-- bolum: Belge ve içerik doğruluğu -->
### README ve imaj etiketi sürümün gerisinde
**Etiket:** proje=pusula-is-takip · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** pusula-is-takip README.md, docker-compose.yml, Dockerfile, docs/PILOT_KURULUM.md (24 Aralık 2026)
**Ne oldu:** README "MCP araçları şimdilik Türkçe" diyordu (İngilizce yanıt vardı), compose etiketi 0.6.0, kurulum belgesi Node.js 22 yazıyordu.
**Kök neden:** Sürüm ve Node bilgisi birden çok yerde elle yazılı; hiçbir test ayrışmayı denetlemiyordu.
**Nasıl yakalandı:** Denetimde belge kodla karşılaştırıldı.
**Düzeltme:** Metinler düzeltildi; etiket package.json sürümüyle, belgedeki Node sürümü Dockerfile ile testte karşılaştırılıyor.
**Kural:** Belgede ya da ayar dosyasında yazan her sürüm numarası bir testle kaynağına bağlanır.
**Koruma:** tests/unit/surumEtiketi.test.js
**Türdeş:** Aynı depoda docs/AJAN.md ve docs/PROJE.md gece koşusunu 02:43 yazıyordu, takvim 00:43: düzeltildi.
**Anahtar:** README, imaj etiketi, sürüm, Node, belge eskimesi
