<!-- bolum: Ürün ve iş mantığı -->
### Hızlı plan aynı kişiyle çalışan tasarımın pahalısını öneriyordu
**Etiket:** proje=sorter-studio · tarih=2026-12-23 · ciddiyet=kritik · bulan=claude · uygulanir=statik
**Nerede:** `src/motor.js` › `hizliPlan`, `src/karar.js` › `hacimNokta`
**Ne oldu:** Günde 100.000 adette 38 kişilik 1,92 milyon €'luk tasarım öneriliyor, yine 38 kişilik 1,02 milyon €'luk olan denenmiyordu.
**Kök neden:** Sıralama yalnız kişi sayısına, eşitse alana bakıyordu; fiyat hiç kullanılmıyordu.
**Nasıl yakalandı:** Portföy denetiminde elenen adaylar da simülasyondan geçirildi.
**Düzeltme:** Sıra toplam maliyete göre, en az kişi ayrı seçenek olarak yazıyor (sorter-studio PR #2).
**Kural:** Öneri veren ekran hangi ölçüye göre seçtiğini yazar ve elenen adayların önerilenden iyi olmadığı testle gösterilir.
**Koruma:** `test/motor.test.js` ve `test/karar.test.js`.
**Türdeş:** WDL konsept karşılaştırması ayrı motor; aynı hata orada henüz aranmadı.
**Anahtar:** öneri, sıralama ölçütü, yatırım, sorter
