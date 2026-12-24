<!-- bolum: Arayüz -->
### Dil değişince bölüm adlarının yarısı çevriliyor, yarısı Türkçe kalıyor
**Etiket:** proje=ivme-oneri-kaizen · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** ivme-oneri-kaizen `lib/i18n.ts`, `lib/i18n/en.json` (24 Aralık 2026)
**Ne oldu:** Türkçe demoda İngilizce seçilince aynı tabloda "Picking" ile "Montaj Hattı" yan yana duruyordu. Kurum kurulumunda da adı sözlüğe rastlayan bölüm ("Toplama") İngilizcede "Picking" görünüyordu; oysa belge "bölüm adı çevrilmez" diyordu.
**Kök neden:** Ekrana giden her yazı ortak sözlükten geçiyor. İlk 12 örnek önerinin adları bu sözlüğe eklenmiş, sonradan büyüyen vitrin verisinin adları eklenmemişti. Örnek veri ile arayüz metni aynı sözlükteydi.
**Nasıl yakalandı:** Portföy denetiminde ekranlar İngilizcede gezilirken.
**Düzeltme:** Örnek veri adları ayrı sözlüğe (`lib/i18n/demo-en.json`) alındı ve yalnız demoda açılıyor. Adlar Türkçe ve İngilizce vitrin verisinin eş alanlarından betikle üretiliyor.
**Kural:** Kullanıcı verisi olabilecek ad (bölüm, birim, lokasyon) arayüz sözlüğüne yazılmaz. Demo verisi için ayrı sözlük tutulur ve eksiksizliği testle ölçülür.
**Koruma:** tests/i18n.test.ts (3b), scripts/i18n/demo-sozlugu.mjs --kontrol
**Türdeş:** Destek Merkezi: arayüz metni derlemede çevrilir, veri değişkeni sözlükten geçmez; İngilizce demo alanı verisini İngilizce üretir, bu hata yok. Pusula'ya bakılmadı.
**Anahtar:** çeviri, yarım çeviri, demo sözlüğü, bölüm adı, kullanıcı verisi, i18n
