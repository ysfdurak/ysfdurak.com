# Zimmet · yeniden denetim (claude/tarama-18, 7a03b9c)

Ortam: kendi klonum, 8422, saat kaydırması süreç düzeyinde (`kaydir.mjs`). Eski sürüm: 3a8fbf6. Deneme alanı + kurum kipi. Betikler: g1, g2 (göç), a1–a3 (API, gün sınırı, MCP, kanca), u1, u2 (360 px, TR/EN), k1 (kurum). Depo testleri klonda 72/72 yeşil; ekran testleri yeniden koşulmadı.

## İddialar

| M | Sonuç | Kanıt |
|---|---|---|
| P01 | Düzelmiş (yeni kayıtta); eski veride **kısmen** (N2, N3) | FL-02 uygunsuz: "Geri aç" 409, teslim 1. kapıda durdu, rapor no U-1 göründü. Eski tarihli uygun açmadı; aynı gün girilen uygun açtı. Aynı gün önce uygun sonra uygunsuz: kapalı |
| P02 | Düzelmiş | FL-03'e 20.12.2025 uygun ve 05.01.2026 uygunsuz girildi: geçerli kontrol 21.09.2026 kaldı, ikisi geçmişte. Yarın ve 366 gün öncesi 400, 365 gün öncesi 200 |
| P03 | Düzelmiş | TB-03: "Kılıf ve şarj aletiyle" ve "Şarj aleti yok" ayrı alanlarda. Eski veride açık zimmetin notu göçle taşındı |
| P04 | Düzelmiş | Okan'ın ayrılıkta hareketi 0; belgesi olmayanda forklift/reach zimmeti 0 (veritabanı sorgusu, 4 alan) |
| P07 | Metin yerinde | Hasar sicili üst açıklaması (kod) |
| P08 | Ekranda düzelmiş, **web kancasında yeni hata** (N1) | Ön seçim yok; durumsuz gönderim "Önce ekipmanın durumunu seç" der; API durumsuz 400. Kurum kipinde de çalıştı |
| P09 | Düzelmiş | Kayıp kararından sonra pano geç iade 0 → 0. MCP'de iz kaldı (N6) |
| P10 | Düzelmiş | TS-03 kayıp: kayıp kutusu 0 → 1, kullanım dışı değişmedi; tür satırında kayıp 1 |
| P11 | TR düzelmiş, **EN CSV düzelmemiş** (N7) | 37 satırda ekran = CSV; alış saatli; hasar CSV'si ve MCP envanter aynı adlar |
| P12 | Düzelmiş | 23:58, 00:02 ve 01:30'da gün sayıları takvime uydu; bugün biten belge 23:58'de geçerli, 00:02'de "1 gün önce". 16.12.2026 kontrolü → 16.12.2027; o gün teslim oldu, ertesi gün "geçti". 12 saat: 20:09 önceki vardiya, 20:11 kayıp şüphesi |
| P13 | Düzelmiş | Kayıp TS-03 listede; işaretlenince sonuçta ve vardiyada göründü, sonra geri açıldı |
| P15 | Düzelmiş, **yan etkisi var** (N4) | Bölge ve ekran değişince 2 işaret durdu |
| P16 | Düzelmiş | Üç sayımda beklenen − bulunan = eksik; kullanım dışı kutusu kapalı |
| P17 | **Kısmen** (N5) | Yazı değişti, ama gösterdiği yol bu vardiyanın zimmetinde yok |
| P18 | Düzelmiş | Teslim ve iade notu ayrı, tarih yıllı (17.12.2026 02:09). İade metni ve imza sırası koddan okundu, basılmadı |
| P22 | **Kısmen** (N8) | Çift nokta gitti, "Blocks (24 hours)" doğru; tekil/çoğul kalmış |
| Kişi seçilmeden kaydolmaz | Düzelmiş | Belge, eğitim şartı, kalıcı zimmet: dokunulmadan gönderilince istek çıkmadı; kişi seçilince üçü de 201. API kişisiz 404 |
| 360 px | Düzelmiş | 19 sayfa × TR/EN: sayfa genişliği hep 360 |

## Yeni bulgular

Ciddiyet: 3 yanlış/kayıp veri · 2 yanıltan akış · 1 küçük. "Yeni" = düzeltmeyle geldi; "eski" = önceden de vardı.

**N1 · 3 · yeni · Bulunan ekipman hasarlı ya da eksik alınınca web kancası gitmiyor.**
Adım: KANCA_URL açık; vardiya > TS-03 "Bulundu, iade al" > Hasarlı > gönder.
Görülen: ekipman kullanım dışı, kancaya hiçbir şey gelmedi. Aynı iade `/api/iade` ile yapılınca `neden: hasarli` geldi.
Beklenen: aynı olay. Neden: `/api/zimmet/:id/kayip` sonucu kancaya bakmadan dönüyor (server/app.js). Eskiden bu yol ekrandan hep "sağlam" yazdığı için görünmüyordu.

**N2 · 3 · yeni · Göç, uygunsuz kontrolün tarihini yanlış kuruyor ve onarım sonrası geçerli kontrolü reddettiriyor.**
Adım: eski sürümde 12.12'de FL-02'ye 05.12 tarihli uygunsuz kontrol gir; yeni sürümle aç; 10.12 tarihli uygun kontrol gir.
Görülen: "Uygunsuz · 12.12.2026"; 10.12 kontrolü "yalnız geçmişe" yazıldı, geri açma 409.
Beklenen: tarih 05.12, 10.12 kontrolü geçerli. Gerçek tarih denetim kaydında duruyor (`kontrol_girildi`, `tarih`, `uygun: false`); göç giriş gününü alıyor (server/store.js).

**N3 · 3 · eski veride kalan · Eski sürümde uygunsuz çıkıp tek cümleyle açılmış ekipman göçten sonra da verilebiliyor.**
Adım: eski sürümde FL-08 11.12 uygunsuz > "denendi sorun yok" ile geri aç; yeni sürümle aç.
Görülen: "Boşta", kontrol "Zamanında"; Ali Yılmaz'a teslim edildi (201).
Beklenen: en azından amire liste. Göç `geri_acildi` olanları bilerek dışarıda bırakıyor; bu tercih düzeltmeler.md'de yazmıyor. Güvenlik sonucu olduğu için karar ister.

**N4 · 2 · yeni · Sayım işaretleri eskiyor ve sonraki kullanıcıya geçiyor.**
Adım a: T-06'yı işaretle > Vardiya'ya geç > bu arada T-06 Mehmet'e teslim edilir > sayıma dön, kaydet. Görülen: T-06 hâlâ işaretli, sonuç "yerinde ama Mehmet'in üzerinde · Adına iade al"; yanlış iade alınabilir.
Adım b (kurum): Amir Bir T-01'i işaretler, Çıkış; aynı sekmede Amir İki girer. Görülen: işaret onun sayımında duruyor. İkisinde de uyarı yok.
Beklenen: çıkışta ve rol değişince boşalsın; taslağın saati görünsün, durumu değişen ekipmanın işareti düşsün.

**N5 · 2 · yeni metin · "Amir, Vardiya ekranından onun adına iade alır" bu vardiyanın zimmetinde çıkmaz.**
Adım: çalışan > #/e/TS-04 (Sibel'de, bu vardiya) > metni izle > amir > Vardiya.
Görülen: "Adına iade al" yalnız önceki vardiyadan kalanlarda var; TS-04 satırında yok. Yol: ekipman sayfası > Kiosk sayfası.
Beklenen: "Bu vardiyada sahada" satırlarına da düğme ya da doğru tarif.

**N6 · 1 · eski · MCP'de adlar tam tek değil.** `vardiya_durumu` içinde `grup: "kayip"` kayıp şüphesi demek, `kayipEkipman` ise gerçek kayıp; `ekipman_gecmisi` kayıp zimmette `iade` zamanını hâlâ dolu veriyor (TS-03). Asistan "iade edildi" diyebilir. Beklenen: `kayip_suphesi` ve iade boş.

**N7 · 1 · eski · İngilizce CSV'de durum Türkçe.** Başlıklar ve kontrol İngilizce, "Durum", "Tür", "Bölge" ve "hayır" Türkçe ("Status: Zimmetli"); ekran İngilizce. P11'in "ekranla aynı" iddiası EN'de tutmuyor.

**N8 · 1 · EN metin.** Vardiya özeti "1 check-outs blocked"; tutanakta "TB-03 · Tablet 3 (Tablet (kalıcı zimmet))".

**N9 · 2 · eski · Kayıp ekipmana uygunsuz kontrol girilince kayıp bilgisi siliniyor.**
Adım: kayıp işaretli FL-01'e 16.12 uygunsuz kontrol gir. Görülen: durum "Kullanım dışı", kayıp sayısı 0.
Beklenen: "Kayıp" kalsın, uygunsuz sonuç yanında dursun.

**N10 · 1 · eski · Kanca belgesi koddan geniş.** docs/SUNUCU_KURULUMU.md `neden` için "kayip" da sayıyor; kodda kayıp kararı kanca göndermiyor. Uygunsuz periyodik kontrol ve elle kullanım dışına alma da göndermiyor (koddan).

## Denenmedi
Yazdırma çıktısı, kurumda fotoğraf yükleme, OIDC, 12 saat sınırının açık duran tarayıcıda kendiliğinden güncellenmesi, göçün yarıda kesilmesi.
