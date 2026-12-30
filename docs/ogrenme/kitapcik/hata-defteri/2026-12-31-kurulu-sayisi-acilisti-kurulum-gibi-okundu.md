<!-- bolum: Ürün ve iş mantığı -->
### "N kurulu" açılış sayısıydı, kurulum sayısı gibi okunuyordu
**Etiket:** proje=ysfdurak.com · tarih=2026-12-31 · ciddiyet=dusuk · bulan=kullanici · uygulanir=vps
**Nerede:** `sunucu/olcum/src/yonetim.js` (`kanalKisa`, ölçüm panelinin ana listesi)
**Ne oldu:** Ana listede "2 kurulu" yazıyordu. Bu sayı kurulu uygulamadan (PWA) açılan oturumdu; bir kişinin iki açılışı iki kurulum gibi okunuyordu. Kurulum anını sayan yeni "kurdu" ifadesi yanına gelince iki ad daha da karışacaktı.
**Kök neden:** Kısa etiket birimi (kişi mi oturum mu) ve neyi saydığını (açılış mı kurulum mu) söylemiyordu; açıklama yalnız fareyle üstüne gelince çıkıyordu.
**Nasıl yakalandı:** Kullanıcı panelde "kurulu" sayısını görüp ayrıntıda PWA yazdığını söyledi.
**Düzeltme:** Ana liste kişiyi sayar ve "N kişi kurulu uygulamadan" yazar; kurulum anı "N yeni kurulum" olarak ayrıdır.
**Kural:** Paneldeki kısa sayı birimini ve neyi saydığını kendi üstünde yazar; ipucu balonuna bırakılmaz.
**Koruma:** `sunucu/olcum/test/pwa-kurulum.test.js` (aynı kişinin üç açılışı bir kişi; site kontrolü iş akışı)
**Türdeş:** Ortak panel bütün projeleri gösterir, hepsinde birlikte düzelir. Kendi panelinde kurulu uygulamayı sayan başka proje arandı: `git grep -E "display-mode: standalone|navigator.standalone|Kurulu uygulama|[}>] kurulu|k(anal|aynak).{0,12}pwa"`: pusula-is-takip@31356fbed8: 0 dosya eşleşti · destek-merkezi@ceb8222382: 0 dosya eşleşti · diyalog-atolyesi@45a9ae4613: 0 dosya eşleşti · termin-olasiligi@f51e0f175f: 0 dosya eşleşti · nabiz@bd8db1296a: 0 dosya eşleşti · zimmet@ef13bda4b8: 0 dosya eşleşti · kalkan@e3d5bde1db: 0 dosya eşleşti · emanet@3dddd0b3cd: 0 dosya eşleşti · ariza-defteri@ac057e93a0: 0 dosya eşleşti · nabiz-analiz@03f1f142f3: 0 dosya eşleşti
**Anahtar:** kurulu, PWA, oturum, kişi, kurulum, kanalKisa
