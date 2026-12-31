<!-- bolum: Belge ve içerik doğruluğu -->
### Nakajima'nın kalite eşiği %99 yerine %99,9 yazılmıştı
**Etiket:** proje=nabiz · tarih=2026-12-29 · ciddiyet=dusuk · bulan=claude · uygulanir=vps
**Nerede:** nabiz `src/cekirdek/oee.js` (`DUNYA_SINIFI`), ysfdurak.com `src/pages/tr/rehber/makine-durus-analizi-oee.md`
**Ne oldu:** Dünya sınıfı OEE'nin kalite eşiği Nakajima adıyla %99,9 yazılmıştı. Kitaptaki eşik %99'un üstü. Ekrandaki %85 değişmedi; yanlış sayı rehber sayfasında okunuyordu.
**Kök neden:** Sayı ikincil kaynaktan alınıp asıl kitabın adıyla yazıldı; `YALIN_YONTEM_KAYNAKLARI.md` "ayrıntı kitaptan doğrulanacak" diyordu.
**Nasıl yakalandı:** Kaynakla kıyas turu (29 Aralık 2026): oee.com'un dünya sınıfı sayfası ve kitabı alıntılayan bir inceleme %99 diyor.
**Düzeltme:** nabiz kodu ve rehber %99'a çekildi.
**Kural:** Kişi adıyla verilen sayı, o kişinin metninden ya da onu doğrudan alıntılayan kaynaktan doğrulanır.
**Koruma:** nabiz `tests/oee-referans.test.js`: eşikler %90, %95, %99 ve çarpımları %85'e yuvarlanır (CI: `npm test`). ortak: yok: alıntının doğruluğu otomatik denetlenemez.
**Türdeş:** Nabız, Arıza Defteri, Teşvik ve site metinlerinde "99,9" arandı; başka OEE eşiği yok.
**Anahtar:** OEE, Nakajima, dünya sınıfı, kalite oranı, %99,9
