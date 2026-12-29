<!-- bolum: Ürün ve iş mantığı -->
### Boyun açısı dik duran kişide fazla okunuyordu (Duruş)
**Etiket:** proje=durus-ergonomi · tarih=2026-12-29 · ciddiyet=orta · bulan=claude · uygulanir=statik
**Nerede:** durus-ergonomi, `angles3` → `ekAcilar`
**Ne oldu:** Gerçek videoda dik duran bir kişinin boynu 14–17° okundu; RULA sınırı 10° olduğundan nötr duruşa fazladan puan verilebiliyordu.
**Kök neden:** Nokta bulma modelinin 3B kulak ve omuz yerleri çekim yönüne göre düzenli kayıyor; formül bunu düzeltemiyor.
**Nasıl yakalandı:** Cevabı bilinen durum (dik duruş) ayrı ölçülünce.
**Düzeltme:** durus-ergonomi #112 (taslak 2.0.26): açı, üretilmiş karelerle eğitilen küçük ağdan okunur. Hata görülmemiş 9 kişide 11,3° → 8,3°.
**Kural:** Bir okuma düzenli yanılıyorsa yeni formül aramadan önce hatanın öğrenilip öğrenilemeyeceğine bakılır. Öğrenen model iki sınavı da geçmeden alınmaz: görülmemiş üretilmiş kişi ve gerçek görüntü.
**Koruma:** `test_acisi_bilinen_kareler` boyun ortancasını 12° altında ister; ölçüm `durus-ergonomi/tools/aci-sinavi/boyun.py`. ortak: yok: başka projede görüntüden açı okunmuyor.
**Türdeş:** Dönme ve yana eğilme aynı ağa geçti; gövde, kol ve diz gerçek videoda kötüleştiği için geçmedi.
**Anahtar:** boyun, nötr, RULA eşiği, düzeltme ağı, sapma
