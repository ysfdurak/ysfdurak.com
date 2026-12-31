<!-- bolum: Claude'un çalışma ortamı -->
### Hız ölçümü ekranın gönderdiği isteği değil başka bir isteği ölçtü
**Etiket:** proje=ivme-oneri-kaizen · tarih=2026-12-30 · ciddiyet=orta · bulan=claude · uygulanir=claude-ortami
**Nerede:** ivme-oneri-kaizen · `tests/ekran/canli_hiz.py` (canlı deneme, ilk hâli)
**Ne oldu:** Yayından önce "kullanıcı 1,88 saniye bekliyor" diye ölçüldü ve yayından sonra belirgin düşüş bekleneceği söylendi. Ölçüm, işlemden sonra bütün durumu istiyordu; gerçek ekran yalnız değişen kayıtları istiyor. Taban olduğundan yüksek çıktı. Yayından sonra da işlem isteğine `yenile` konmadığı için yeni yol hiç ölçülmedi.
**Kök neden:** Ölçüm betiği ekranın koduna bakılmadan, uç noktanın adıyla yazıldı. Eski ve yeni sürüm ayrı koşularda karşılaştırıldı; koşular arasında aynı isteğin süresi 492 ile 925 ms arasında oynuyor.
**Nasıl yakalandı:** Yayından sonraki ölçüm "yanıt durumu taşımıyor" deyince; ekran testi ise taşıdığını doğruluyordu.
**Düzeltme:** Ölçüm ekranın sorgusunu kullanır ve iki yolu aynı koşuda, sırayla ölçer. Yanıt durumu taşımazsa kırmızı olur.
**Kural:** Hız ölçümü ekranın gönderdiği isteğin aynısını gönderir. İki yöntem aynı koşuda, dönüşümlü ölçülür; ayrı koşuların süreleri kazanç diye yazılmaz. Kazanç ölçülmeden söz verilmez.
**Koruma:** `ivme-oneri-kaizen/.github/workflows/canli-test.yml` (yayından sonra elle koşar; yanıt durumu taşımazsa durur).
**Türdeş:** Portföydeki öteki hız ölçümleri (ortak yük testi) uygulamanın kendi tarayıcı senaryosunu kullanıyor; tek tek denetlenmedi.
**Anahtar:** hız, ölçüm, taban, karşılaştırma, yenile
