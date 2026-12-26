# Zor veri girdi takımı

27 Aralık 2026 zor veri turunda birden çok projede çıkan hata türlerinin hazır girdileri. Kurallar tek yerde:
`docs/KONTROL_LISTESI.md` → "Kural: zor veri". Burada yalnız dosyalar ve her birinde BEKLENEN sonuç durur.

**Kullanım:** Dosya ya da tarihli kayıt okuyan proje bu klasörü kendi testine kopyalar (ör. `tests/zor-veri/`), her dosyayı
kendi içe aktarma yolundan geçirir ve aşağıdaki beklentiyi sınar. Aynı beklentiler makine için `beklenen.json` içindedir.
Dosyalar UTF-8, ayraç noktalı virgül, satır numarası başlık dahil 1'den sayılır. Projeye uymayan dosya (ör. tarih okumayan
araçta `tarih-yazimlari.csv`) atlanır; atlanan dosya testte nedeniyle yazılır.

| Dosya | Kural | Beklenen |
|---|---|---|
| `alan-fazla.csv` | K4 | Sütunlar kaydırılmaz. Uyarı: 2 satırın alan sayısı başlıkla tutmuyor; ilk örnek: satır 4. Okunan + atlanan = 6. Tutan 4 satırın adet toplamı 25. |
| `alan-eksik.csv` | K4 | Eksik alan boş sayılıp sessizce geçilmez. Uyarı: 2 satırın alan sayısı başlıkla tutmuyor; ilk örnek: satır 3. Okunan + atlanan = 6. |
| `kapanmamis-tirnak.csv` | K4 | Kapanmamış tırnak satır 4 diye bildirilir. Satır 4 ve sonrası tek hücreye yutulup sessizce atlanmaz; içe aktarma ya durur ya da okunan + atlanan = 6 tutar ve atlananın nedeni yazar. |
| `sayi-yazimi.csv` | K3 | tutar_ing ve oran_ing iki türlü okunabilir (tek ayraç + üç hane): araç hangi yazımı seçtiğini açıkça söyler, kullanıcı değiştirebilir, seçilene kadar toplam "kesin değil" görünür. tutar_tr belirsiz değildir: 23.876,00. |
| `anahtarlar.csv` | K3 | Yedi ayrı anahtar: 1E3 ile 1000, 5E2 ile 500, 00123 ile 123, -123 ile 123 eşleşmez. Baştaki sıfır için bilinçli eşleştirme varsa kullanıcıya gösterilir ve geri alınabilir; işaret ve üs asla kendiliğinden düzeltilmez. |
| `tarih-yazimlari.csv` | K3 | İlk 11 satır aynı gündür (11 Ocak 2026); iki sürüm karşılaştırılırken yazım farkı "değişti" sayılmaz. Son satır tanınmaz: "tarih olarak tanınmadı, metin olarak karşılaştırıldı" notu çıkar, sessizce boş ya da başka tarih olmaz. |
| `harf-anahtarlari.csv` | K3 | Karşılaştırma büyük küçük harfe duyarsızsa ilk dört satır eşleşir (I, İ, ı, i tek harf sayılır); son satır eşleşmez (ANK-03, ank-04). |
| `zaman-damgalari.csv` | K1 | UTC 20:30 Türkiye 23:30: aynı günde kalır. UTC 21:30 Türkiye 00:30: sonraki güne, aya ve yıla sayılır. Kasım 1, Aralık 2, Ocak 2027 1 kayıt. |

**K2 ve K5 için dosya yok:** sınır projeye göre değişir (test: sınır + 1 kayıtla özet gerçek sayıyı verir, dışa aktarma ya tamdır
ya da "kesildi" notu taşır); okunamayan parça girdi türüne özgüdür (test: tanınmayan parça varken sonuç "bilinmiyor" olur).

**Değişiklik:** Yeni bir zor girdi bulununca önce buraya eklenir (`beklenen.json` ile birlikte), sonra projelere kopyalanır.
