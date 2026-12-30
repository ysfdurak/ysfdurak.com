<!-- bolum: Claude'un çalışma ortamı -->
### Kırmızı kalan koşu raporu yalnız son 100 koşuya bakıyordu, üç kırmızı haftalık test görünmedi
**Etiket:** proje=ysfdurak.com,sirdas,ivme-oneri-kaizen · tarih=2026-12-30 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** ysfdurak.com · `araclar/portfoy/sure.py`
**Ne oldu:** Yeni yazılan "ana dalda kırmızı kalan koşular" bölümü tek kırmızı gösterdi, kullanıcıya "tek kırmızı kaldı" denildi. Oysa Sırdaş'ın, İvme'nin ve sitenin haftalık hoyrat testi de kırmızıydı.
**Kök neden:** Rapor deponun ana daldaki son 100 koşusunu istiyordu. Çok iş koşan depoda haftalık testin son koşusu bu listenin dışında kalıyor; listede olmayan test "kırmızı değil" sayılıyordu.
**Nasıl yakalandı:** Kullanıcı ertesi gün durumu sorunca açık bir issue (Sırdaş, üst üste üç kırmızı) raporla çelişti; her iş akışı tek tek sorulunca üçü de çıktı.
**Düzeltme:** Listede görünmeyen etkin iş akışlarının son koşuları ayrıca sorulur.
**Kural:** Sayfalanan bir listeden "yok" sonucu çıkarılmaz: aranan her öğe için ayrı kanıt aranır, görülemeyen öğe temiz sayılmaz.
**Koruma:** ortak: `araclar/portfoy/test_sure.py` `test_son_yuz_kosuda_gorunmeyen_haftalik_test`.
**Türdeş:** Aynı betikteki süre bölümü de son 100 koşuya bakar; orada görünmeyen uzun işi artık işin kendi süre sınırı keser.
**Anahtar:** per_page, sayfalama, haftalık test, rapor, yanlış temiz
