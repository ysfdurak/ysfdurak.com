<!-- bolum: Güvenlik ve gizlilik -->
### Ekip arkadaşı başkasının işinin terminini değiştirebiliyordu
**Etiket:** proje=pusula-is-takip · tarih=2026-12-24 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** Pusula iş ayrıntısı, API ve MCP termin aracı (24 Aralık 2026)
**Ne oldu:** Üye, başkasına atanmış acil işin terminini 30 gün ileri alıp önceliğini düşürebiliyordu; geciken iş "zamanında" görünüyordu. Belge "termini işi yöneten değiştirir" diyordu.
**Kök neden:** Yetki alan alan eklenmişti (durum, sorumlu, ekip…). Listede olmayan her alan serbestti.
**Nasıl yakalandı:** Belgedeki kural ile gerçek davranış tek tek karşılaştırılınca.
**Düzeltme:** İçerik yalnız sorumlusu ve işi yönetenin (kullanıcı kararı). Kural tersine çevrildi: serbest alanlar yazılır, yeni alan kendiliğinden korunur.
**Kural:** Alan bazlı yetkide izin verilenler listelenir, yasaklananlar değil.
**Koruma:** `pusula-is-takip` tests/unit/yetkiAsma.test.js.
**Türdeş:** Emanet, Kalkan, Zimmet'te tarih alanını çalışan değiştiremiyor.
**Anahtar:** termin, içerik yetkisi, izin listesi, ekip arkadaşı
