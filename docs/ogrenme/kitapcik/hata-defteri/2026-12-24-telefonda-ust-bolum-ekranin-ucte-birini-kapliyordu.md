<!-- bolum: Arayüz -->
### Telefonda üst bölüm ekranın üçte birini kaplıyordu
**Etiket:** proje=emanet · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** emanet · `web/index.html`, `web/stil.css` (24 Aralık 2026)
**Ne oldu:** 360×640'ta demo etiketi, dil, ad ve çıkış ayrı satırlara bölündü: Türkçede 191, İngilizcede 237 piksel.
**Kök neden:** Her yeni öğe çubuğa eklenmiş, dar ekranda satır satır bölünmesi "sığıyor" sayılmıştı. Taşma testi yüksekliğe bakmaz.
**Nasıl yakalandı:** 24 Aralık 2026 denetimi: üst bölümün yüksekliği ölçüldü.
**Düzeltme:** Az kullanılan öğeler "Menü"de; üst bölüm 105 piksel. Menü içeriğin üstüne açılır, sayfa kaymaz.
**Kural:** Telefonda üst bölümün yüksekliği de testle sınırlanır. Çubuğa öğe eklerken İngilizce metinle 360 pikselde ölçülür.
**Koruma:** emanet `tests/test_kalan_24.py`
**Türdeş:** zimmet (ZIM-07, aynı turda düzeltildi); kalkan üst çubuğu da kalabalık (rapora yazıldı).
**Anahtar:** telefon, üst çubuk, menü, 360 px
