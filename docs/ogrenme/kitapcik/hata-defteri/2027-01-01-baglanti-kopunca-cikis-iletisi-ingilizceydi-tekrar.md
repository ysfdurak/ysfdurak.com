<!-- bolum: Arayüz -->
### Bağlantı kopunca çıkış iletisi İngilizceydi (tekrar)
**Etiket:** proje=destek-merkezi · tarih=2027-01-01 · ciddiyet=orta · bulan=hoyrat-test · uygulanir=vps,worker
**Nerede:** app/ui.tsx `logout`, app/entry.tsx, lib/ag.mjs
**Ne oldu:** "Failed to fetch" göründü; HTML yanıtta oturum açıkken giriş ekranı açıldı.
**Kök neden:** Yakalanan hatanın ham iletisi ekrana yazılıyordu.
**Nasıl yakalandı:** İleri hoyrat turu (31 Aralık 2026); testi yapmayan ikinci ajan yeniden üretti.
**Düzeltme:** destek-merkezi#97: fetch tek yerde sarıldı (`agKoru`); çıkışta oturumun açık kaldığı söylenir.
**Kural:** Tarayıcının ham ağ iletisi ekrana yazılmaz; ağ hatası tek yerde çevrilir.
**Koruma:** `destek-merkezi/tests/kalan-ocak.test.mjs`
**Türdeş:** Ağ hatasını tanıyıp çeviren kod arandı. `git grep -E "Failed to fetch|agHatasi|agKoru|hataMetni\(|instanceof TypeError|Bağlantı kurulamadı"`: ysfdurak.com@49b5b15511: 2 dosya eşleşti (ölçüm betiği, ekrana yazmaz) · aday_atolyesi@46b9f9460d: 3 dosya eşleşti (her istek "Bağlantı kurulamadı" yazar) · ivme-oneri-kaizen@9755b7d09f: 7 dosya eşleşti (ortak `hataMetni` çevirir) · pusula-is-takip@31cee8fae0: 1 dosya eşleşti (`apiFetch` çevirir) · diyalog-atolyesi@2ecc7c54a6: 0 dosya eşleşti · termin-olasiligi@ed9e8c8cc9: 0 dosya eşleşti · nabiz@f7d902c549: 1 dosya eşleşti (`agHatasi` ile tanınır, Türkçesi yazılır) · zimmet@6404e5b0d4: 1 dosya eşleşti (sunucudaki giriş isteği; ekranda kendi iletisi var) · kalkan@32759aa76d: 2 dosya eşleşti (`agHatasi` ile tanınır) · emanet@e890263feb: 1 dosya eşleşti (Türkçesi yazılır) · ariza-defteri@a643a6732e: 1 dosya eşleşti (Türkçesi yazılır) · nabiz-analiz@4d4fe7c132: 0 dosya eşleşti
**Anahtar:** Failed to fetch, çıkış, HTML yanıt
