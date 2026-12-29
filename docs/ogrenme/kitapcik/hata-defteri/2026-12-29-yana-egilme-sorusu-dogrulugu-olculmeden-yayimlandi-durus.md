<!-- bolum: Ürün ve iş mantığı -->
### Yana eğilme sorusu, doğruluğu ölçülmeden yayımlandı (Duruş)
**Etiket:** proje=durus-ergonomi · tarih=2026-12-29 · ciddiyet=dusuk · bulan=claude · uygulanir=statik
**Nerede:** durus-ergonomi, `ONERI` (2.0.23)
**Ne oldu:** Program fotoğraftan "Gövde yana eğik görünüyor" diye soruyordu. Açısı bilinen 595 karede bu okuma eğik kişilerin yandan %18'ini, önden %8'ini yakalıyordu; düz duranların %5–17'sinde de boşuna soruyordu. Puana kendiliğinden girmediği için sonuç bozulmadı, ama sorulmaması "yok" sanılabilirdi.
**Kök neden:** Makale fotoğraflarında gözle "çoğu yerinde" denildi; kaçırılanlar sayılmadı. Yalnız çıkan uyarılara bakmak kaçırmayı göstermez.
**Nasıl yakalandı:** İkinci fotoğraf özelliğinin yararı ölçülürken.
**Düzeltme:** durus-ergonomi #110: önden karede omuz-kalça çizgisi farkı kullanılır, öteki yönlerde sorulmaz, ekranda "görüntüden güvenilir okunmaz, kendin işaretle" yazar.
**Kural:** Görüntüden gelen her öneri iki sayıyla yayımlanır: gerçek durumların kaçını yakaladı, olmayanların kaçında boşuna sordu.
**Koruma:** `test_yana_egilme_ocra_giysi` eğik ve düz önden kareyi dener; ölçüm `durus-ergonomi/tools/aci-sinavi/ikiyon.mjs`. ortak: yok: başka projede görüntüden öneri üretilmiyor.
**Türdeş:** Dönme önerisi de zayıf (yakalama %6–16, boşuna %3–5); uyarı metni ona göre yazıldı.
**Anahtar:** yakalama oranı, yanlış uyarı, öneri, yana eğilme
