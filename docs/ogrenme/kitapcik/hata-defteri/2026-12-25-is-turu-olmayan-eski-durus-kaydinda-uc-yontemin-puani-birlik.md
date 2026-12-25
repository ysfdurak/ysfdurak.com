<!-- bolum: Ürün ve iş mantığı -->
### İş türü olmayan eski duruş kaydında üç yöntemin puanı birlikte çıkıyordu
**Etiket:** proje=durus-ergonomi · tarih=2026-12-25 · ciddiyet=yuksek · bulan=kullanici · uygulanir=statik, masaustu
**Nerede:** durus-ergonomi · `results`, `hasM`, `regionLv`, `recUyari` (tools/i18n/source.html), web ve masaüstü 2.0.18
**Ne oldu:** Ana ekrandaki dört eski kayıtta REBA, RULA ve OWAS yan yana yazıyordu. Rapor, risk tablosu ve vardiya dağılımı en yüksek düzeyli olanı alıyordu: koli kaldıran kişide REBA 3 yerine RULA 5 öne çıkıyordu. 16 Aralık kararı iş başına tek yöntemdi.
**Kök neden:** İş türü alanı sonradan eklendi. Alanı boş kayıt için kod "yöntem belli değilse hepsini göster" dedi; test de bu davranışı doğru sayıyordu ("sonuçları değişmez").
**Nasıl yakalandı:** Kullanıcı Windows ekran görüntüsünde gördü ve "aynı işte ikisi birden normal mi" diye sordu.
**Düzeltme:** İş türü yoksa puan yok. Kartta "İş türünü seç" çıkar, seçilince yalnız işe uyan yöntem hesaplanır; rapor da önce iş türünü sorar (durus-ergonomi #94, 2.0.19).
**Kural:** Yeni bir kural zorunlu alan getirdiğinde alanı boş eski kayıtlar da denenir. Alan boşsa eski davranışa dönülmez; kullanıcıya eksik olan sorulur.
**Koruma:** durus-ergonomi/tools/e2e/arayuz-test.py (iş türü olmayan kayıt: kartta ve risk tablosunda puan çıkmaz)
**Türdeş:** Bu oturumda açık olan Otopano, ShiftFlow, Destek Merkezi ve Video İş Etüdü depolarında yöntem seçen başka kayıt yok; Video İş Etüdü'nde yöntem etütle birlikte seçiliyor. Öteki depolara bakılmadı.
**Anahtar:** REBA, RULA, OWAS, iş türü, eski kayıt, boş alan, geriye uyum
