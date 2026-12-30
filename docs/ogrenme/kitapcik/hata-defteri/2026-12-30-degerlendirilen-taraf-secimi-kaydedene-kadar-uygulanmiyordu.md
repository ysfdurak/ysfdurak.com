<!-- bolum: Ürün ve iş mantığı -->
### Değerlendirilen taraf seçimi kaydedene kadar uygulanmıyordu, boştaki kol ölçülüyordu (Duruş)
**Etiket:** proje=durus-ergonomi · tarih=2026-12-30 · ciddiyet=yuksek · bulan=claude · uygulanir=statik
**Nerede:** durus-ergonomi, `pozOku` (taraf seçimi), `#pSide`, `uaBase`
**Ne oldu:** Tek kolla boya yapan kişide program sarkan kolu ölçtü: üst kol 119° yerine 5°, 125° yerine 14°. Kullanıcı tarafı değiştirse de noktalar ve puan aynı kaldı. Başın üstündeki bir kol da -151° okunup 4 yerine 2 puan aldı.
**Kök neden:** Taraf alanı yalnız kaydederken okunuyordu; yardım metni ise seçilen tarafın kullanıldığını söylüyordu. Taraf seçilmeyince ölçüt "kameraya daha iyi görünen" idi, işi yapan kol sorulmuyordu.
**Nasıl yakalandı:** Yayımlanmış bir makalenin 15 iş fotoğrafı programa okutulunca, çizilen noktalara gözle bakılarak.
**Düzeltme:** durus-ergonomi #125 (2.0.32): taraf değişince noktalar yeniden bulunur; öteki kol belirgin biçimde daha zorsa sorulur; -90°'nin altındaki üst kol başın üstünde sayılır.
**Kural:** Hesabı etkileyen her alan değiştiği anda sonuca yansır. Program iki seçenekten birini kendisi seçiyorsa ve öteki daha riskli sonuç veriyorsa bunu söyler.
**Koruma:** `durus-ergonomi/tools/e2e/arayuz-test.py` → `test_oteki_kol`: taraf değişince noktaların yeri değişmeli, soru iki dilde görünmeli. ortak: yok: başka projede görüntüden taraf seçilmiyor.
**Türdeş:** Duruş'ta aynı karttaki not alanı da kaydederken okunuyor, ama hesaba girmiyor.
**Anahtar:** taraf, kol, sağ sol, RULA, tek kolla iş
