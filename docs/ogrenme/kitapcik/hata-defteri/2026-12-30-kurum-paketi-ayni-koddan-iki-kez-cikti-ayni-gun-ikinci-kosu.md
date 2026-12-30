<!-- bolum: Sunucu, yük ve yayın -->
### Kurum paketi aynı koddan iki kez çıktı, aynı gün ikinci koşu ana dalı kırmızı bıraktı (İngilizce Atölyesi)
**Etiket:** proje=ingilizce-ogrenme-atolyesi · tarih=2026-12-30 · ciddiyet=dusuk · bulan=claude · uygulanir=statik
**Nerede:** ingilizce-ogrenme-atolyesi, `.github/workflows/kurum-paketi.yml`
**Ne oldu:** 27 ve 28 Aralık paketleri aynı commit'ten üretildi. 28 Aralık'ta aynı gün ikinci koşu "zaten var" diye düştü, ana dal iki gün kırmızı göründü.
**Kök neden:** "Son paketten beri değişiklik yok" denetimi Release'in `createdAt` alanına bakıyordu; o alan yayın zamanı değil, etiketlenen commit'in tarihidir. Aynı gün ikinci paket de hiç düşünülmemişti.
**Nasıl yakalandı:** Ana dalı kırmızı kalan iş akışları tek tek incelenirken.
**Düzeltme:** ingilizce-ogrenme-atolyesi #77: etiketi `.github/betik/paket-etiketi.sh` seçer; paketlenmiş commit atlanır, aynı gün yeni kod `-2` alır.
**Kural:** "Bu kod yayımlandı mı" sorusu tarihle değil commit kimliğiyle yanıtlanır.
**Koruma:** `tests/kurum_paketi_test.py` beş durumu gerçek git deposuyla dener. ortak: yok: tarihle etiketlenen paket yalnız bu depoda var.
**Türdeş:** Bütün depoların iş akışlarında `createdAt` arandı: yok, başka depoda bu karşılaştırma kullanılmıyor.
**Anahtar:** createdAt, release, etiket, kurum paketi, zamanlanmış iş
