<!-- bolum: Claude'un çalışma ortamı -->
### Site için öneri listesi depoya bakılmadan yazıldı, üç madde zaten yapılmıştı
**Etiket:** proje=ysfdurak.com · tarih=2026-12-26 · ciddiyet=dusuk · bulan=claude · uygulanir=claude-ortami
**Nerede:** Search Console incelemesi ve rakip karşılaştırması sohbeti (26 Aralık 2026)
**Ne oldu:** Kullanıcıya "rehber başlıklarını uzun sorgulara göre yeniden yaz", "rehberlere yazar satırı ekle" ve "form PDF'lerine başlık ve rehber adresi ekle" önerildi. Depo açılınca üçünün de yapılmış olduğu görüldü: başlıklar 16–18 Aralık'ta yazılmış, şablonda ad ve güncelleme satırı ile kişi yazarı vardı, 30 PDF'in hepsi başlık ve rehber adresi taşıyordu. Kullanıcı yazar satırı için var olmayan bir eksik üzerinden karar verdi; alt alan adlarındaki API adresleri için önerilen robots.txt engeli de gereksizdi (uçlar zaten `X-Robots-Tag: noindex` dönüyor, engel bu başlığın okunmasını önlerdi).
**Kök neden:** Öneriler canlı sayfanın görünen kısmından ve rakip sayfalardan çıkarıldı; şablon, `src/data/arama.ts`, `docs/kararlar.md` ve `public/dosya/` okunmadan "sende yok" denildi.
**Nasıl yakalandı:** Uygulamaya geçilip depo klonlanınca.
**Düzeltme:** Üç madde plandan çıkarıldı ve kullanıcıya nedeniyle söylendi; yazar satırı kararı doğru bilgiyle yeniden soruldu.
**Kural:** Site ya da proje için "eksik" denmeden önce depo oturuma eklenir; şablon, veri dosyaları ve `docs/kararlar.md` okunur, dosyalar komutla sayılır (ör. `pdfinfo`, yanıt başlıkları). Öneri listesi kullanıcıya bundan sonra gider.
**Koruma:** `CLAUDE.md` → "Claude'un çalışma ortamı" maddesi (her oturumda yüklenir). Otomatik denetim yok: hata bir sohbet yanıtında, depo dışında oluşuyor; koda bağlanacak bir çıktı yok.
**Türdeş:** Portföydeki her proje için aynı; kural ortak dosyada.
**Anahtar:** öneri, depo okunmadan, yazar satırı, başlık, PDF, robots.txt, X-Robots-Tag, Search Console
