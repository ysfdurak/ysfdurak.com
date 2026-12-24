<!-- bolum: Belge ve içerik doğruluğu -->
### Belgeler olmayan bağlantıyı ve yanlış dosya adını anlatıyordu
**Etiket:** proje=ariza-defteri · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** ariza-defteri · README, kurulum/KURULUM.md, package.json, compose açıklaması (24 Aralık 2026)
**Ne oldu:** README Emanet ve Usta'nın veriyi buradan okuduğunu söylüyordu; Emanet kodunda bağlantı yok. Kılavuz veritabanına ariza.db diyordu, gerçek ad ariza-defteri.db.
**Kök neden:** Belge kapsam dokümanındaki plandan yazıldı, plan değişince belge değişmedi. Dosya adı koddan değil akıldan yazıldı.
**Nasıl yakalandı:** 24 Aralık 2026 denetimi: belgedeki her iddia kodda arandı.
**Düzeltme:** Cümleler bugünkü bağlantılara göre yazıldı (Nabız yazar ve okur, Nabız Analiz okur); dosya adı düzeltildi.
**Kural:** Belgedeki dosya adı, ayar adı ve "şu uygulama okur" cümlesi koddan doğrulanır; mümkünse testte karşılaştırılır.
**Koruma:** ariza-defteri `tests/denetim-24.test.js` (AD-10)
**Türdeş:** Öteki kılavuzlarda veritabanı dosya adları doğru. nabiz-analiz ve emanet kılavuzu var olmayan docs/MCP.md'yi, emanet kılavuzu kodda karşılığı olmayan APP_URL ve MCP_ENABLED ayarlarını anıyordu; düzeltildi, emanet'te test kılavuzdaki her ayar adını kodda arar.
**Anahtar:** kılavuz, veritabanı adı, bağlantı, belge kod uyuşmazlığı
