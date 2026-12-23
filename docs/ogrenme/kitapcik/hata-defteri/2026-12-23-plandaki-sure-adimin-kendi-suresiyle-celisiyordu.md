<!-- bolum: Ürün ve iş mantığı -->
### Plandaki süre adımın kendi süresiyle çelişiyordu
**Etiket:** proje=ingilizce-ogrenme-atolyesi · tarih=2026-12-23 · ciddiyet=dusuk · bulan=claude · uygulanir=hepsi
**Nerede:** İngilizce Atölyesi Bugün planı (`planSteps`)
**Ne oldu:** Ünite adımı sabit 8 dk sayılıyordu; aynı satırda ilk adım için ~12 dk yazıyor ve iki adım isteniyordu. 90 dakikalık deneme de 10 dk sayılıyordu.
**Kök neden:** Süre verilmeyen adıma sessiz varsayılan değer konmuştu.
**Nasıl yakalandı:** Ekrandaki iki süre yan yana okununca.
**Düzeltme:** Süre kalan adımların toplamından ve açıklamada yazan süreden hesaplanır.
**Kural:** Aynı büyüklük iki yerde gösteriliyorsa ikisi tek kaynaktan hesaplanır; eksik değere sessiz varsayılan konmaz.
**Koruma:** `tests/uretim_test.py` plan süresini adımların toplamıyla karşılaştırır.
**Türdeş:** Tahmini süre gösteren diğer projelerde aranmadı, bakılacak.
**Anahtar:** süre, varsayılan değer, tek kaynak, plan
