<!-- bolum: Ürün ve iş mantığı -->
### Hasarlı forklifti amir tek başına geri açıyordu
**Etiket:** proje=zimmet · tarih=2026-12-25 · ciddiyet=yuksek · bulan=kullanici · uygulanir=vps
**Nerede:** Zimmet, ekipman sayfası ve `durumDegistir`
**Ne oldu:** Freni ya da çatalı arızalı diye kullanım dışına düşen aracı vardiya amiri ya da depo yöneticisi bir gerekçe yazıp yeniden kullanıma açabiliyordu. Sahada bu karar İSG uzmanınındır.
**Kök neden:** Yeniden açma genel "durum değiştir" yetkisine bağlanmıştı; terminal ile forklift aynı kuralla açılıyordu. Kararın sahibi sorulmamıştı.
**Nasıl yakalandı:** İşleyiş turundaki "kim ne yapar" sorusuna Yusuf cevap verince.
**Düzeltme:** `isg` rolü ve `isg_onayi` yetkisi eklendi; kullanım dışı aracı yalnız bu rol açar, yönetici de açamaz (zimmet 0.8.0).
**Kural:** Güvenlik kararı rütbeye değil uzmanlığa bağlanır; geri açma yetkisi ekipmanın riskine göre ayrılır.
**Koruma:** `zimmet` tests/isg-onayi.test.js, her PR'da.
**Türdeş:** Kalkan'da ekipmanı kullanıma alma zaten yalnız İSG uzmanında. Arıza Defteri ve Nabız'da kullanım dışı ekipmanı açma işlemi yok.
**Anahtar:** İSG onayı, yeniden kullanıma açma, forklift, yetki, işleyiş turu
