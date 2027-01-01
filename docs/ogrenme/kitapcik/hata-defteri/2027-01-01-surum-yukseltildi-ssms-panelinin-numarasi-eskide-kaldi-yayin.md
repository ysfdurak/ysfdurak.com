<!-- bolum: Sunucu, yük ve yayın -->
### Sürüm yükseltildi, SSMS panelinin numarası eskide kaldı; yayın paketi durdu
**Etiket:** proje=sorgu-haritasi · tarih=2027-01-01 · ciddiyet=orta · bulan=claude · uygulanir=masaustu
**Nerede:** sorgu-haritasi `ssms-eklenti/source.extension.vsixmanifest`, `surum.yml`
**Ne oldu:** 0.13.1 ana dala girdi, site yenilendi, ama yayın paketi oluşmadı: SSMS panelinin sürümü 0.13.0'da kalmıştı. PR'daki bütün denetimler yeşildi.
**Kök neden:** Sürüm numarası dokuz dosyada ayrı ayrı yazılı. Yükseltirken panelin dosyası atlandı; eşitliği yalnız yayın adımı denetliyordu, o da birleşmeden sonra koşar.
**Nasıl yakalandı:** Birleşmeden sonra yayın listesine bakıldı; son sürüm hâlâ v0.13.0 görünüyordu, iş akışının kaydında neden yazıyordu.
**Düzeltme:** Panel 0.13.1 yapıldı. sorgu-haritasi #107.
**Kural:** Yayın adımının istediği her koşul PR'da da sınanır. Aynı sayı birden çok dosyada duruyorsa eşitliği test eder.
**Koruma:** `sorgu-haritasi/tests/surum.test.mjs` (dokuz yerdeki numara DURUM.md ile aynı; düzeltmeden önce kırmızıydı). ortak: yok: sürümün yazıldığı dosyalar her projede farklı, çoğunda tek yerde
**Türdeş:** video-zaman-etudu: Desktop.csproj 2.11.0, DURUM.md ile aynı; Core.csproj yalnız kitaplık sürümü · destek-merkezi, durus-ergonomi, butce-sapmasi-rapor-otomasyonu, ShiftFlow, otopano: bu tür paket dosyasında ayrı sürüm yok. measure-sieve'e elle bakıldı, geride kalan numara yok. Arama `git grep -E "[Vv]ersion\W{0,6}[0-9]+\.[0-9]+"`: destek-merkezi@4fd1b670e4: 0 dosya eşleşti · durus-ergonomi@3642e67bc4: 0 dosya eşleşti · video-zaman-etudu@670abf1337: 2 dosya eşleşti (Desktop/Desktop.csproj, Core/Core.csproj) · butce-sapmasi-rapor-otomasyonu@d24af936c0: 0 dosya eşleşti · ShiftFlow@e66db303b4: 0 dosya eşleşti · otopano@b85532bfac: 0 dosya eşleşti
**Anahtar:** sürüm numarası, vsixmanifest, yayın paketi, SSMS paneli, sürüm eşitliği
