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
**Türdeş:** Ortak panel bütün projeleri gösterir, hepsinde birlikte düzelir.
**Anahtar:** kurulu, PWA, oturum, kişi, kurulum, kanalKisa
