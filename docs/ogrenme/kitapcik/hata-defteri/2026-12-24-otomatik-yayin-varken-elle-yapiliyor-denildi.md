<!-- bolum: Claude'un çalışma ortamı -->
### Sunucuda otomatik yayın varken "kurulumlar hâlâ elle" denildi
**Etiket:** proje=ysfdurak.com · tarih=2026-12-24 · ciddiyet=orta · bulan=kullanici · uygulanir=claude-ortami
**Nerede:** Açık işler aktarımı (yapılacaklar sohbeti), 24 Aralık 2026
**Ne oldu:** Claude, 19–20 Aralık'ta konuşulan "sunucuya otomatik yayın" işini açık sandı ve "kurulumlar hâlâ elle yapılıyor" dedi. Oysa başka sohbetlerde 22 Aralık'tan beri `ysf-guncelle` kurulmuştu (5 dakikada bir, test kapısı, öncesinde yedek, sağlık denetimi, bozuksa eski imaja dönüş, kendini güncelleme).
**Kök neden:** Doğrulama yalnız bir kelimeyle (`git grep mola`) yapıldı; son commit'lere, `sunucu/` dosyalarına ve öteki sohbetlere bakılmadı. Paralel sohbetlerde ilerleyen bir iş, bu sohbetin eski durumuyla aktarıldı.
**Nasıl yakalandı:** Kullanıcı.
**Düzeltme:** Durum `ysf-guncelle` koduyla (`sunucu/guncelle/guncelle.py`) ve son commit'lerle doğrulandı; açık iş olarak aktarılmadı.
**Kural:** Bir sohbetten kalan işi "açık" diye aktarmadan önce ana dalın son commit'lerine, ilgili klasöre ve geçmiş sohbet aramasına bakılır; tek kelimelik arama "yapılmamış" demek değildir.
**Koruma:** CLAUDE.md "Açık işler listesi" maddesi: sohbetten kalan işi aktarmadan önce `git log origin/main --since=<o gün>` ve sohbet araması. Otomatikleşmiyor: sohbet geçmişi depodan okunamıyor, kontrol Claude'un aktarım adımında.
**Türdeş:** yok: aynı yanlış aktarım 20 Aralık'ta canlı liste için yaşandı ve uyarıyla kapandı (birleşmemiş PR); bu kez birleşmiş iş başka sohbetteydi.
**Anahtar:** otomatik yayın, ysf-guncelle, paralel sohbet, eski durum, aktarım, doğrulama
