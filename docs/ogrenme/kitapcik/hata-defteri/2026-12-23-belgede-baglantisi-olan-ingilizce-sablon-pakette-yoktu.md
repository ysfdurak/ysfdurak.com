<!-- bolum: Belge ve içerik doğruluğu -->
### Belgede bağlantısı olan İngilizce şablon pakette yoktu
**Etiket:** proje=butce-sapmasi-rapor-otomasyonu · tarih=2026-12-23 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** Bütçe Sapması `docs/POWER_QUERY.md`, `.gitignore`, 5.11.0 paketi (23 Aralık 2026)
**Ne oldu:** Belge İngilizce Power Query şablonuna bağlantı veriyordu ama dosya ne depoda ne yayımlanan pakette vardı. İngilizce kullanıcı şablonu bulamazdı.
**Kök neden:** `.gitignore` bütün xlsx dosyalarını dışarıda tutuyor, Türkçe şablon istisna olarak eklenmiş, İngilizcesi eklenmemişti. Dosya üretildi, `git add -A` onu sessizce atladı.
**Nasıl yakalandı:** Windows denemesi için paketten şablon alınırken dosya bulunamadı.
**Düzeltme:** İstisna eklendi, şablon depoya ve pakete girdi; içindeki Türkçe kalıntılar ve ay adları çevrildi (butce-sapmasi-rapor-otomasyonu #67).
**Kural:** Geniş bir `.gitignore` kuralının altına yeni bir ürün dosyası eklenirken istisnası da eklenir; dosyanın depoya girdiği CI'da denetlenir.
**Koruma:** `butce-sapmasi-rapor-otomasyonu/python/tests/test_grafik_yerlesimi.py` İngilizce şablonu depodan açar; dosya yoksa kırmızı (ilk koşuda tam bunu yakaladı).
**Türdeş:** 14 yerel depodaki belgelerde var olmayan dosyaya bağlantı arandı; ürünü etkileyen başka örnek çıkmadı.
**Anahtar:** gitignore, eksik dosya, kırık bağlantı, İngilizce şablon, Power Query
