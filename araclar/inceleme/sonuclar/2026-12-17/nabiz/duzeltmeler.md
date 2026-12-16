# Nabız düzeltmeleri (dal claude/cok-gozlu-17-ara, push yok)
T = tests/cok-goz.test.js (24 test; eski sürümde 23'ü kırmızı, biri kurum kipinde çift saymayı koruyan bekçi) · E = tests/ekran/ekran.json (eski 8081: 30 bulgu, yeni: 0)

| M | Sonuç | Koruma |
|---|---|---|
| M1 | düzeltildi: deneme alanının bitmiş duruşu Kayıp/Pareto/kullanılabilirliğe katılır; kurumda eklenmez. Kalan sınır: kurumda elle duruş Pareto'ya girer ama OEE oranına girmez (Arıza Defteri'nin vardiya satırları değişmiyor); form bunu yazar | T, E |
| M2 | K; metinle: etiket süresinin sayılmadığı Kayıp'ta yazıyor | – |
| M3 | K; metinle (aynı not) | – |
| M4 | düzeltildi: payda ilk kontrol gününden | T, E |
| M5 | düzeltildi: ekipman sayılıyor | T, E |
| M6 | düzeltildi: süren duruş da "Duruyor" | T, E |
| M7 | düzeltildi | E |
| M8 | düzeltildi: kutu hep görünür, işaretlenince renk Kırmızı | E |
| M9 | düzeltildi (taslak) | E |
| M10 | düzeltildi: etiketsiz emniyet sorunu = duruyor, 7 gün izlenir | T, E |
| M11 | düzeltildi: operatörün ikinci kontrolü silmez; etiket ya da teknisyen/şef kontrolü kaldırır (bu son koşul benim kararım) | T, E |
| M12 | K, dokunulmadı | – |
| M13 | düzeltildi: sonuç ve kontrol ekranı açık etiketleri gösterir | T, E |
| M14 | K; rol metni "kapatır" oldu (bakım kaydı vaadi kalktı) | – |
| M15 | düzeltildi: hız kaybı OEE'den | T, E |
| M16 | düzeltildi: duruş kayıpları ayrı toplanır, OEE dışı kalan yazar | T, E |
| M17 | düzeltildi: depo kalitesi ideal süreyle ağırlıklı | T |
| M18 | düzeltildi (bir ondalık) | – |
| M19 | düzeltildi (bir ondalık) | – |
| M20 | K, dokunulmadı | – |
| M21 | düzeltildi: kural doğruydu, örnek veri üreteci duran etikete 3 gün yazıyordu | T |
| M22 | K; form metnine "emniyet maddesi bugün" eklendi | – |
| M23 | düzeltildi: 409 "zaten açık", git ya da yine de aç | T, E |
| M24 | düzeltildi: ekipman başına bir süren duruş | T |
| M25 | düzeltildi: isteğe bağlı başlangıç zamanı (en çok 7 gün geri) | T |
| M26 | düzeltildi | – |
| M27 | düzeltildi: iki rozet birlikte | – |
| M28 | düzeltildi: geciken üstte, kapalıda son kapanan üstte; arama eklenmedi (yeni özellik) | T |
| M29 | metinle: "Atanmadan kapatıldı"; çağrılanı sorumlu yapmak ürün kararı | – |
| M30 | düzeltildi (30 dk) | E |
| M31 | düzeltildi | E |
| M32 | K, dokunulmadı | – |
| M33 | düzeltildi: alan altında kalıcı uyarı | E |
| M34 | düzeltildi: ölçek bütün türleri kapsıyor | E |
| M35 | düzeltildi: yıllık arıza sayısı yazıyor | – |
| M36 | bırakıldı: "biraz uzatılınca" metni Nabız Analiz deposunda | – |
| M37 | K | – |
| M38 | K | – |
| M39 | düzeltildi | T |
| M40 | düzeltildi: iki dönem de 90 gün | T |
| M41 | düzeltildi: cümle eksiz kuruldu | T |
| M42 | K | – |
| M43 | metinle: bulgunun tabanı yazıyor | – |
| M44 | düzeltildi | – |
| M45 | düzeltildi | T |
| M46 | K | – |
| M47 | düzeltildi: kontrolü eksik ekipman önerilir | E |
| M48 | düzeltildi (CSV ayracı ; ve ondalık , aynı kaldı: ortak şablon) | T |
| M49 | düzeltildi | T |
| M50 | düzeltildi | duman (EN) |
| M51 | düzeltildi (A/P/Q) | – |
| M52 | düzeltildi | – |
| M53 | düzeltildi | E |
| M54 | düzeltildi: 600 px altında düğme sayfa sonunda. Canlıdaki ortak ölçüm düğmesi (olcum.js) ayrı, ona dokunulmadı | E |
| M55 | düzeltildi: ekran başına sekme başlığı, bağlantı en az 28 px | – |
| M56 | düzeltildi | T, E |
| M57 | K | – |
| M58 | düzeltildi: hedef_iz tablosu; etikette, listede, Özet'te, CSV'de | T, E |
| M59, M60 | K | – |
| M61 | düzeltildi: kontrol kuyruğuna katıldı (fotoğraf saklanmaz, ekran söyler) | T, duman |
| M62, M63, M64 | K | – |
| M65 | düzeltildi | T, E |
| M66 | düzeltildi: Uygun değil: "…" | – |
| M67, M68, M69, M70 | K | – |
| M71 | düzeltildi: "diğer (n)" | T, E |
| M72 | düzeltildi: not yalnız o durum varsa | – |
| M73, M74, M75 | düzeltildi | E |
| M76 | düzeltildi: dört kutu yan yana; 760 px sütun kaldı | – |
| ek 1 | düzeltildi: yavaş gelen eski ekran, yeni açılan formun üstüne çiziliyordu | E |
| ek 2 | düzeltildi: oturum bitince (401) bekleyen kayıt kuyruktan siliniyordu | test yok |
| ek 3 | düzeltildi: koyu temada uyarı kutusu zemini açık renkte kalıyordu | – |

Düzeltilenlerde üretilemeyen bulgu çıkmadı; "Koruma –" olanlar kodda ya da ekranda görülerek doğrulandı, ayrı testi yok. Dokunulmayan K maddeleri ayrıca yeniden üretilmedi.

## Hata defteri adayları
1. Aynı soruya iki sorgu. Ne oldu: liste, Özet ve kontrol sonucu duran ekipmanı farklı sayıyordu. Kök neden: her ekran kendi koşulunu yazmış. Düzeltme: tek `duranlar()`. Kural: iki ekranda görünen durum tek fonksiyondan gelir. Koruma: ekran.json esit.
2. Dönem paydası. Ne oldu: 7 günlük kayıt 30 güne bölündü, uyum %20 çıktı. Kök neden: payda seçilen dönemden alındı; düzeltme daha önce yalnız 7 adım ekranına yapılmıştı. Düzeltme: ortak `kayitliDonem()`. Kural: bir hesap hatası düzeltilince aynı hesabı yapan diğer yerler aranır. Koruma: 7 ve 30 gün eşitlik testi.
3. Sorun yalnız etiketle iz bırakıyordu. Ne oldu: emniyet maddesi "Sorun var" kaldı, ekipman hazır göründü. Kök neden: ikinci adım (etiket) atılmazsa ilk adımın sonucu kullanılmıyordu. Düzeltme: `etiketsizSorunlar()`. Kural: iki adımlı akışta yarıda kalan ilk adım görünür kalır. Koruma: birim testi ve rastgele kural.
4. Geç gelen yanıt. Ne oldu: eski ekranın yanıtı yeni formun üstüne çizildi. Kök neden: okuma bitince hangi ekranda olunduğuna bakılmıyordu. Düzeltme: ekran numarası eskiyse yanıt atılır. Kural: zaman uyumsuz çizim önce ekranın hâlâ aynı olduğuna bakar. Koruma: ekran.json "Geç gelen eski ekran".
5. Çift yuvarlama. Ne oldu: 19/21 %91 göründü. Kök neden: oran önce üç basamağa, sonra tam sayıya yuvarlandı. Düzeltme: sunucu ham oran döndürür. Kural: yuvarlama bir kez, gösterimde yapılır. Koruma: 19/21 testi.
