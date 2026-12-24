<!-- bolum: Ürün ve iş mantığı -->
### İki kayıttan bakım önerisi üretiliyordu
**Etiket:** proje=nabiz-analiz · tarih=2026-12-24 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** Nabız Analiz raporu (24 Aralık 2026)
**Ne oldu:** 1 bakım ve 1 arızayla "forklift bakım aralığı 180 güne uzatılabilir" deniyordu. Az kayıtlı kurumun gerçek verisine de "sentetik" yazılıyordu.
**Kök neden:** Öneri eşiği yalnız modelin çalışıp çalışmadığına bakıyordu; en az kayıt şartı yoktu.
**Nasıl yakalandı:** Yeni kurulmuş kurum gözüyle, neredeyse boş veriyle açılınca.
**Düzeltme:** Türlerin hepsinde veri yetersizse öneri verilmez; kaç kayıt olduğu ve ne yapılacağı yazılır.
**Kural:** Sayıya dayanan her öneri en az veri şartını taşır. Kurum kipi ilk hafta verisiyle (0, 1, 2 kayıt) denenir.
**Koruma:** `nabiz-analiz` tests/test_kuruma_hazir.py.
**Türdeş:** Nabız OEE'si iş adedi girilmeden yorum yapıyordu; aynı turda kapatıldı.
**Anahtar:** az veri, öneri, ilk hafta, sentetik
