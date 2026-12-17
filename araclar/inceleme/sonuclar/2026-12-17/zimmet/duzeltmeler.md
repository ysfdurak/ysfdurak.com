# Zimmet · düzeltmeler (tarama 18)

Testler: K = `tests/kayit-dogrulugu.test.js` (günün üç saatinde), V = `tests/veri-kurallari.test.js`, A = `tests/api.test.js`, E = `tests/ekran/ekran.json`. Hepsi düzeltilmemiş kodda kırmızı, düzeltilmişte yeşil; sonuçlar en altta.

| M | Sonuç | Test |
|---|---|---|
| P01 | Düzeltildi: uygunsuz sonuç ayrı tutulur (`son_uygunsuz`), yalnız yeni uygun kontrol açar; uygunsuz raporda da numara alanı var (isteğe bağlı). Eski veritabanı göçü var | K P01, K göç, E |
| P02 | Düzeltildi: geçerli olan en yeni tarihli kontrol; yarının tarihi de artık reddedilir. Rapor no zorunluluğu bırakıldı (kural) | K P02, E |
| P03 | Düzeltildi: `teslim_notu` ayrı sütun; açık zimmetlerin notu göçle taşınır (kapanmışların notu zaten silinmişti, geri gelmez) | K P03, E |
| P04 | Düzeltildi: Okan'ın ayrılıkta hareketi, dönüşte belgeli ekipmanı yok. Aynı denetim Volkan'ın belgesi dolduktan sonra aldığı forklifti de kapsar (belge artık gün sonunda biter) | V, E |
| P05, P06, P14, P19, P20, P21, P23, P24 | Bırakıldı (K) | |
| P07 | Metinle: hasar sicili, kontrolde bulunan kusurun orada sayılmadığını yazar | |
| P08 | Düzeltildi: iade ekranına gider, durum önceden seçili gelmez; API de durumsuz "bulundu"yu reddeder | K P08, E |
| P09 | Düzeltildi: iade ve süre boş, "Kayıp · tarih"; geç iade sayısına girmez | K P09, E |
| P10 | Düzeltildi: pano ve vardiyada ayrı "Kayıp" kutusu; tür satırında da ayrı | K P09, E |
| P11 | Düzeltildi: tek durum sözlüğü (`gorunenDurum`) ekran, CSV, hasar sicili ve MCP'de; alışta saat. CSV'de "Durum" sütununun değerleri değişti ("Uygun" yerine Boşta/Zimmetli…) | K P11, E |
| P12 | Düzeltildi: bütün gün farkları Türkiye takvim gününden; 12 aylık kontrol takvimde aynı güne düşer | K P12, E |
| P13 | Düzeltildi: kayıp sayım listesinde; bulunursa sonuçta ve vardiyada görünür | K P09-P13, E |
| P15 | Düzeltildi: işaretler bölge ve ekran değişince durur | E |
| P16 | Düzeltildi: sayılmayanın kutusu kapalı; beklenen − bulunan = eksik | K, E (rastgele) |
| P17 | Metinle (ekran ve 403 iletisi) | K P08 |
| P18 | Düzeltildi: iade metni, imza sırası, yıllı tarih. Yeni metin hukuk onayı ister (ekranda yazıyor) | E |
| P22 | Düzeltildi: "kayip" anahtarı, EN "24 saat" ve tekil/çoğul, çift nokta, yönetici iadesi metni, "bu vardiyanın sonunda", bitiş tarihi iletisi | K P22, i18n |

**Taramada olmayan, çıkan iki hata:** İngilizcede "Periyodik kontrol geçti" rozeti "Periodic inspection passed" (başarılı) yazıyordu, "overdue" oldu. Belge, eğitim şartı ve kalıcı zimmet formları dokunulmadan gönderilince listedeki ilk kişiye kayıt yazıyordu; kişi artık seçilmeden kaydolmaz (E, `bos`).

**Göz raporu:** 1, 2, 3, 5, 6, 12, 13, 14 düzeltildi. 4: envanter, hasar, belgeler ve hareketler telefonda kart. 7: deneme kartında "kapı" açıklandı. 11: zorunlu bilgi etikette, kayıp düğmesi ayrı; onay eklenmedi. 15: QR'lar baştan yüklenir, Yazdır hepsini bekler. Başlığın sarı banda yapışması düzeldi. 8, 9, 10 kullanıcıya.

## Yeniden denetim (Y/yeniden-denetim.md)

| N | Sonuç | Test |
|---|---|---|
| N1 | Düzeltildi: "bulundu" ile hasarlı/eksik alınan ekipman da kancaya gider (iki yol tek işlevden geçer) | A web kancası |
| N2 | Düzeltildi: göç, kontrolün tarihini denetim kaydından alır; denetim satırı yoksa giriş günü. Sonradan girilen uygun kontrol da tarihine göre sayılır | K N2 (3 durum) |
| N3 | Bırakıldı, kullanıcıya soruldu; sınır PROJE_REHBERI §9b'de yazılı | |
| N4 | Düzeltildi: taslak kişiye bağlı, çıkışta ve rol değişince boşalır; durumu değişen ekipmanın işareti düşer ve söylenir; son işaretin saati görünür. Sayım ekranı açıkken değişen durum ancak ekran yeniden açılınca yakalanır | E |
| N5 | Düzeltildi: "Bu vardiyada sahada" satırlarında "Adına al" | E |
| N6 | Düzeltildi: MCP'de `kayip_suphesi`, `kayipSuphesi`; kayıpta `iade` boş, `kayipKarari` ayrı | A MCP (geçmişteki `iade` alanı testsiz) |
| N7 | Düzeltildi: İngilizce CSV'de durum, tür, bölge, evet/hayır İngilizce | A |
| N8 | Düzeltildi: tutanakta tür adı, 11 iletide tekil/çoğul | i18n denetimi (yalnız katalog uyumu) |
| N9 | Düzeltildi: kayıp kalır; bulununca uygun kontrole kadar kullanım dışı | K N9 |
| N10 | Belge kodla eşitlendi; yeni kanca olayı eklenmedi | |

## Kullanıcıya
0. **Önce bu (güvenlik, N3):** eski sürümde periyodik kontrolü uygunsuz çıkıp "denendi" notuyla geri açılmış ekipman, yükseltmeden sonra da verilebiliyor. Göç bunları kapatsın mı, amire liste mi göstersin, yoksa elle mi bakılsın?
1. Üzerinde ekipman varken belgesi/eğitimi düşen kişi ve "arızalı" bildirilen ekipman için vardiyada uyarı grubu ve "iadede kullanım dışına al" işareti olsun mu? (P05, P06)
2. Bir kişi aynı anda forklift, reach truck ve transpalet alabiliyor; sürülen araçlardan tek zimmet kuralı ister misin? (P21; P24 ikinci tablet uyarısı da)
3. Sayımda eksik çıkan ekipman vardiya ekranında "aranacak" diye görünsün mü; kaybolan tablet için kayıp/çalıntı tutanağı açılsın mı? (P14, P19)
4. QR okutan ilk ziyaretçi ekipman sayfasına dönsün mü; kiosk seçili kişinin alamayacağı ekipmanı soluk gösterip QR/kod araması sunsun mu? (P20, göz 8, 9)
5. Periyodik kontrolde rapor no zorunlu olsun mu, türün süresini aşan belge bitişi (12 aylık eğitime 10 yıl) onay istesin mi? (P02, P23)

## Hata defteri adayları
1. **Olumsuz sonuç yalnız nota yazıldı.** Ne oldu: uygunsuz kontrolden sonra forklift "Zamanında" göründü ve tek cümleyle açıldı. Kök neden: yalnız olumlu sonucun tarihi saklanıyordu. Düzeltme: son uygunsuz kontrol ayrı sütunda, yalnız yeni uygun kontrol siler. Kural: bir denetimin olumsuz sonucu da durumdur, metne değil alana yazılır. Koruma: kayit-dogrulugu P01, ekran testi rastgele kuralı.
2. **Son girilen, en yeni sanıldı.** Ne oldu: eski tarihli kontrol kâğıdı geçerli kontrolü ezdi. Kök neden: UPDATE tarihe bakmıyordu. Düzeltme: tarih karşılaştırılır, eski kayıt geçmişe yazılır. Kural: geriye dönük tarih girilebilen her kayıtta durum en yeni tarihten hesaplanır. Koruma: kayit-dogrulugu P02.
3. **Gün farkı saatten hesaplandı.** Ne oldu: gece 01:30'da 6 gün "5 gün", 12 gün "13 gün önce" yazdı. Kök neden: milisaniye farkı / 24 saat. Düzeltme: iki tarihin Türkiye takvim günü çıkarılır. Kural: "kaç gün" sorusu tek `gunFark` işlevinden geçer, testi 01:30 ve 23:50'de de koşar. Koruma: kayit-dogrulugu P12, ekran testi.
4. **Örnek veri kendi kuralını çiğnedi.** Ne oldu: eğitim bekleyen kişinin üzerinde forklift vardı. Kök neden: üretici kapıları çağırmadan zimmet yazıyor, test yalnız çakışmaya bakıyordu. Düzeltme: hareketler o anki belge ve şartla yeniden oynatılır. Kural: sentetik veri uygulamanın bütün kurallarından geçirilir. Koruma: veri-kurallari.
5. **Aynı sütun iki anlam taşıdı.** Ne oldu: iade notu teslim notunu sildi; kayıp kararı da iade tarihine yazıldığı için "geç iade" sayıldı. Kök neden: `iade_notu` ve `iade` başka iş için de kullanıldı. Düzeltme: ayrı sütun ve kapanış türü. Kural: bir sütuna ikinci anlam yüklenmez; sayım yapan her sorgu kapanış türüne bakar. Koruma: kayit-dogrulugu P03, P09.

## Son koşu (8181cc2)
`npm test` 79/79 · çeviri denetimi ve `tara.py` temiz · duman testi geçti · ekran testleri yeni ortak araçla: düzeltilmiş sürüm 48 denetim, 0 bulgu; düzeltilmemiş sürüm (8402) aynı ayarla 20 bulgu (`eski-surum.txt`). Ayardaki geçici çözümler kaldırıldı. GitHub'daki CI koşmadı (push yok). PIN'li kurum kurulumunda yeni sayım taslağı ekrandan denenmedi; demoda rol değişimiyle denendi.
