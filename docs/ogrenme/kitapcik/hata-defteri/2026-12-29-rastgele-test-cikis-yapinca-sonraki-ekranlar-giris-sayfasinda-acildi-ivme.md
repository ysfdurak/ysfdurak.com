<!-- bolum: Claude'un çalışma ortamı -->
### Rastgele test çıkış yapınca sonraki ekranlar giriş sayfasında açıldı (İvme)
**Etiket:** proje=ivme-oneri-kaizen · tarih=2026-12-29 · ciddiyet=dusuk · bulan=hoyrat-test · uygulanir=hepsi
**Nerede:** ivme-oneri-kaizen · `tests/ekran/ekran.json`
**Ne oldu:** Hoyrat testinin rastgele bölümü 26 Aralık'tan beri "denetim tamamlanamadı" ile kırmızıydı. Bütün ekranlar aynı oturumu paylaşıyor; rastgele tıklama Çıkış düğmesine denk gelince son iki ekran hiç denenmeden kalıyordu.
**Kök neden:** Ortak oturumlu testte oturumu kapatan düğme hariç tutulmamıştı; hata iletisi de ekranda ne olduğunu söylemiyordu.
**Nasıl yakalandı:** İletiye ekrandaki yazı eklenince giriş sayfası göründü. Yerelde tekrar etmiyordu.
**Düzeltme:** Çıkış düğmesi rastgele bölümde hariç; bekleme iletisi ekrandaki yazıyı taşır.
**Kural:** Ortak oturumla koşan testte oturumu kapatan düğme hariç tutulur; "bulunamadı" iletisi ekranda ne olduğunu da yazar.
**Koruma:** ivme-oneri-kaizen `tests/ekran/ekran.json` (`hoyrat.haric`). ortak: yok: çıkış düğmesinin adı projeye göre değişiyor, haftalık koşu kırmızı olunca iletiden anlaşılır.
**Türdeş:** Ortak oturum kullanan öteki on depoda rastgele bölüm bu PR'larda yeşil geçti.
**Anahtar:** hoyrat, ortak oturum, çıkış, tamamlanamadı
