<!-- bolum: Sunucu, yük ve yayın -->
### Yük senaryosu çift kayıt gönderdi, uygulamanın doğru reddi her gece hata sayıldı
**Etiket:** proje=destek-merkezi · tarih=2026-12-24 · ciddiyet=dusuk · bulan=claude · uygulanir=vps
**Nerede:** Destek Merkezi `tools/yuk-testi/senaryo.js` (k6) (24 Aralık 2026)
**Ne oldu:** Gece yük testinde Destek yedi gecenin hepsinde 25-31 hata verdi (%0,02-0,03), hepsi `kaydet 400`. İleti: "Kadir Özer için bu gün, bu vardiyada aynı bölüme destek zaten girilmiş (DST-0001)".
**Kök neden:** Senaryo destek kaydının kişisini (p1/p2) ve gününü (1-5 gün sonrası) rastgele seçiyordu. Demo alanındaki kayıtla çakışınca uygulamanın çift giriş kuralı kaydı doğru olarak reddetti. Gerçek kullanıcı formda "zaten girilmiş" uyarısını görür ve başka gün seçer; senaryo bunu yapmıyordu.
**Nasıl yakalandı:** Yedi gecenin tablosunda her gece tekrar eden küçük hata; k6 hata dağılımı günlüğünde ileti okundu.
**Düzeltme:** Senaryo kayıttan önce durumu okuyup boş kişi/gün seçiyor (`bosSecim`, uygulamanın `duplicateOf` kuralıyla aynı: iptal ve ret edilenler sayılmaz, vardiyasız kayıt her vardiyayı doldurur). Boş yer kalmazsa kayıt açmıyor (destek-merkezi, dal `yuk-cift-kayit-yok`).
**Kural:** Yük senaryosu gerçek kullanıcının formda göreceği uyarıya uyar. İş kuralına takılan isteği ya göndermez ya da yük katmanında iş kuralı reddi (`ret_alani`) olarak tanımlar; ikisi de yoksa doğru red hata bütçesini yer.
**Koruma:** `tests/yuk-senaryo.test.mjs` (her PR'da `npm test`): senaryonun seçtiği her kayıt `applyAction`'dan geçer, boş yer kalmayınca kayıt açılmaz, iptal/ret/başka vardiya yeri doldurmaz; eski senaryoda kırmızı.
**Türdeş:** 17-23 Aralık gecelerinin hata dökümü tarandı. Nabız ve Zimmet'in `409`ları `ret_alani` ile iş kuralı reddi sayılıyor; Kalkan kurumun `403`'leri yalnız 17 Aralık'ta var, sonraki gecelerde yok. Her gece tekrarlayan başka senaryo kaynaklı hata yok (nabiz-kurum'un 401'i ayrı kayıtta). Pusula'nın k6 dağılımındaki `yenileme 0` satırları bağlantı kopmasıdır, tek tük.
**Anahtar:** k6, yük senaryosu, çift kayıt, 400, iş kuralı, hata bütçesi, Destek Merkezi
