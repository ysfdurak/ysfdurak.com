<!-- bolum: Ürün ve iş mantığı -->
### Seri ve oyun sayısı 500 kayıtlık geçmiş sınırından sayıldı: seri 167. günde takıldı
**Etiket:** proje=kivilcim-zihin-oyunlari · tarih=2026-12-27 · ciddiyet=yuksek · bulan=claude · uygulanir=statik
**Nerede:** kivilcim-zihin-oyunlari, `games.js` (endGame), `app.js` (kayitBirlestir, renderProgress), `content.js` (playStreak, week)
**Ne oldu:** Günde 3 oyun oynayanın serisi 167. günde takılıp kaldı; 30 gün × 20 oyunda seri 25 göründü. "Oyun oynanan gün" aynı biçimde eksik, "Tamamlanan oyun" 600 oyunda 500 yazdı.
**Kök neden:** Geçmiş depo dar diye son 500 kayda kırpılıyor; seri, oynanan gün ve oyun sayısı sonradan aynı listeden türetildi. Sınır belgede yalnız yıldız için yazılıydı.
**Nasıl yakalandı:** Zor veri turu (27 Aralık 2026): 30 gün × 20 ve 200 gün × 3 oyunluk kayıt, bağımsız hesap oynanan günleri saymak; denetçi elle benzetimle doğruladı (tavan(500 / günlük oyun)).
**Düzeltme:** kivilcim-zihin-oyunlari #47: oynanan günler ayrı ve kırpılmadan (`user.gunler`, gün başına tek kayıt), oyun sayısı ayrı (`user.toplamOyun`) tutulur; eski kayıt açılışta geçirilir (`ozetHazirla`), kayıt `gecmiseYaz` ile yazılır.
**Kural:** K2: özet (sayı, seri, toplam) kırpılmış listeden hesaplanmaz; liste sınırlanacaksa özetin dayandığı veri ayrı tutulur ve sınır belgede yazar.
**Koruma:** kivilcim-zihin-oyunlari `tests/seri_test.py` (CI: `kontroller.yml`, `python3 tests/seri_test.py "$(which google-chrome)"`; gerçek endGame ile 30×20, 200×3, 501 oyun, eski kayıtla geçiş, gün ve yıl sınırı). ortak: yok: sınır projeye özgü bir sabit, tarama kuralıyla yakalanmıyor.
**Türdeş:** Aynı sınırdan okuyan öteki özetler arandı: haftalık şerit düzeltildi; yıldızlar, karttaki en iyi sonuç ve düzey işaretleri hâlâ son 500 kayıttan (belgede ve DURUM.md "Bilinen sınır"da yazıyor, karar bekliyor). Gün sabit Türkiye saatiyle kesiliyor, cihaz yereliyle değil (K1 sorusu, karar bekliyor).
**Anahtar:** seri, art arda gün, 500 kayıt, geçmiş sınırı, slice(-500), sessiz üst sınır, K2, geçiş, localStorage
