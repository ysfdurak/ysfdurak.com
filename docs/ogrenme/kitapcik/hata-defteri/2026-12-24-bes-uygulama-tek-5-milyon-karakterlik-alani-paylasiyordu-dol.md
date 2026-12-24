<!-- bolum: Ürün ve iş mantığı -->
### Beş uygulama tek 5 milyon karakterlik alanı paylaşıyordu; dolunca ilerleme de yazılmıyordu
**Etiket:** proje=kesit-sql,kesit-python,kesit-powerbi,kesit-istatistik,kesit-excel · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** kesit.ysfdurak.com altındaki beş uygulama; kod yerleri KGH-01 ile aynı (24 Aralık 2026)
**Ne oldu:** Uzun taslaklar ortak alanı doldurunca ders ilerlemesi de kaydedilmiyordu. Yedek almayana 30 günlük hatırlatma yoktu. Excel ve İstatistik tarayıcıdan kalıcı saklama istemiyordu.
**Kök neden:** Taslak ile ilerleme aynı metnin içinde, aynı değerde sayılıyordu. Beş uygulamanın aynı adreste tek depoyu paylaştığı tasarımda hesaba katılmamıştı.
**Nasıl yakalandı:** Denetimde depo sınırı ölçülünce.
**Düzeltme:** Yer yoksa önce uygulamanın kendi taslakları kayıttan çıkar, ilerleme yazılır, ekranda söylenir. Kalıcı saklama kullanıcı sayfaya dokunduktan sonra bir kez istenir. 30 gündür yedek almayana şerit çıkar; kapatılırsa 30 gün susar. SQL, Python ve Power BI'daki eski 'on ders bitirdin, yedekle' kartı şerit varken gösterilmez.
**Kural:** Yer dolunca neyin önce feda edileceği yazılıdır: taslak önce, ilerleme en son. Yeni hatırlatma eklenince eskisiyle üst üste gelmediğine bakılır.
**Koruma:** KGH-01'deki kayıt testlerinin 'yer dolunca' ve 'yedek hatırlatması' adımları
**Türdeş:** Beş Kesit'e bakıldı. Bir uygulama öbürünün taslağını silmez; alanı başka bir Kesit doldurduysa yalnız uyarı verilir.
**Anahtar:** kota, QuotaExceededError, navigator.storage.persist, yedek hatırlatması, taslak
