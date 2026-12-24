<!-- bolum: Belge ve içerik doğruluğu -->
### Kurulum kılavuzu başka uygulamadan kalma satırlar taşıyordu
**Etiket:** proje=nabiz-analiz · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** nabiz-analiz · kurulum/KURULUM.md, kurulum/compose.yml (24 Aralık 2026)
**Ne oldu:** Ters vekil örneği Nabız'ın adresini bu servise bağlıyordu. Kalıcı verisi olmayan servise yedek komutu, yapmadığı MTBF/MTTR analizi ve olmayan docs/MCP.md yazılmıştı.
**Kök neden:** Kılavuz ortak şablondan üretildi, uygulamaya uymayan bölümler çıkarılmadı.
**Nasıl yakalandı:** 24 Aralık 2026 denetimi: kılavuzdaki her satır servisin koduyla karşılaştırıldı.
**Düzeltme:** İlgisiz bölümler silindi; yerine Nabız'a bağlama anlatıldı.
**Kural:** Şablondan gelen kılavuzda servis dışarı açılıyor mu, veri tutuyor mu, gösterdiği dosya var mı sorulur.
**Koruma:** nabiz-analiz `tests/test_denetim_24.py` (test_kilavuz_bu_servisi_anlatir)
**Türdeş:** nabiz, zimmet, kalkan, emanet ve ariza-defteri kılavuzlarında olmayan docs/ dosyası arandı: Emanet'te docs/MCP.md çıktı.
**Anahtar:** kurulum kılavuzu, şablon kalıntısı, ters vekil, yedek
