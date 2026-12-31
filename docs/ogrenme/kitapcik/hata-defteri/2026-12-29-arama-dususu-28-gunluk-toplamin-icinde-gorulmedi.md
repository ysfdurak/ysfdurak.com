<!-- bolum: Claude'un çalışma ortamı -->
### Arama düşüşü 28 günlük toplamın içinde görülmedi
**Etiket:** proje=ysfdurak.com · tarih=2026-12-29 · ciddiyet=yuksek · bulan=kullanici · uygulanir=claude-ortami
**Nerede:** Search Console → Performans; 26 Aralık incelemesi, `docs/kararlar.md`
**Ne oldu:** İngilizce Atölyesi 16 Aralık'tan beri sıfır gösterim alıyordu. 26 Aralık'ta "görünürlük hızla büyüyor" denildi, sekiz sayfası "gösterim alıyor" diye derinleştirildi.
**Kök neden:** 28 günlük toplam, düşüşten önceki günleri de içeriyordu. Site geneli sabit kaldı, çünkü İngilizce rehberlerin gösterimi artıyordu; alt alan adına ve güne göre ayrı bakılmadı.
**Nasıl yakalandı:** Kullanıcı "site gösterimi ve konum kötüleşiyor" deyince alt alan adı süzgeciyle günlük tablo açıldı.
**Düzeltme:** Karar kaydı düzeltildi; 16 Ocak ölçümünün tabanı düşüş sonrası günlere göre yazıldı.
**Kural:** Arama raporu yorumlanmadan önce her alt alan adının günlük gösterimine ayrı bakılır. Sayfa seçmeden önce son 7 günün gösterimi okunur, 28 günlük toplam yetmez.
**Koruma:** `docs/kararlar.md` 29 Aralık kaydı ve 16 Ocak görevinin metni. Otomatik denetim yok: rapor yalnız oturum açılmış Search Console ekranında.
**Türdeş:** "Kesit dizin durumu tek günlük rapordan okundu" kaydı: aynı rapor, ters yönde aynı yanılgı.
**Anahtar:** Search Console, gösterim, 28 gün, alt alan adı, toplam gizler
