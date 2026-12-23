# Yıldız Ev & Yaşam: ortak demo evreni (evren kitabı)

Portföydeki iş uygulamalarının örnek verisi tek bir kurgusal şirkette geçer. Aynı kişi her uygulamada aynı unvanla,
aynı forklift aynı kodla, aynı olay aynı tarihte görünür: Arıza Defteri'nde duran FL-03'ün TPM kartı Nabız'da,
şarj alanındaki riski Kalkan'da, onunla ilgili öneri İvme'de, işi Pusula'da olur. Hepsi kurgudur.

- **Kaynak:** `uret.py` → `evren.json`, kitap `kitap.py` (`kitap_giris.md` + veri) (sürüm {surum}). Elle düzenlenmez; `uret.py` değişir, yeniden üretilir.
- **Projeye kopyalama:** `bash sablonlar/evren/esitle.sh <proje klasörü>` → `<proje>/evren/evren.json`. Kopya elle
  değişmez; haftalık güvenlik taramasındaki `kopya-sapma` kuralı ayrılan kopyayı bildirir.
- **Denetim:** `python3 araclar/demo-verisi/denetle.py --depolar <taze klonlar>`: evren kopyası yok, evren dışı kişi ya da
  ekipman kodu geçiyor mu. Kapsamdaki projeler `araclar/portfoy/envanter.json`'da `"evren": true`.
- **Kapsam:** iş uygulamaları (İvme, Pusula, Destek Merkezi, Emanet, Arıza Defteri, Nabız, Nabız Analiz, Kalkan, Zimmet,
  Termin Olasılığı, ShiftFlow, Bütçe Sapma, Duruş, Video Zaman Etüdü, Teşvik Laboratuvarı). Genel kitleye dönük araçlar ve
  Kesit serisi evrene bağlı değildir (kullanıcı kararı, 18.12.2026).

## Kurallar

1. Kişi, depo, ekipman, mağaza, tedarikçi ve kategori **evrenden** gelir; proje yalnız kendi kayıtlarını (arıza, öneri,
   çağrı, görev…) üretir. Evrende olmayan bir kişi gerekiyorsa önce `uret.py`'ye eklenir.
2. **Kodlar kalıcıdır.** Kod silinmez, adı değişmez; yerine yenisi eklenir (projelerdeki eski kayıtlar koda bağlıdır).
3. Rol etiketi (`rol`) projeler arası ortak sözlüktür; proje kendi yetki rolünü bundan türetir (ör. Kalkan'da
   `vardiya_amiri` → "amir"). Aynı kişi bir uygulamada şef, öbüründe amir olmaz.
4. İngilizce demo aynı yapıyı `ad_en` / `unvan_en` alanlarıyla kullanır; şirket adı İngilizcede *Yildiz Home & Living*. Kişi adları da İngilizcedir (mağaza, şehir ve tedarikçi adı aynı kalır).
   Kaydı Türkçe tutan sunuculu uygulama `adlar-en.mjs` ya da `adlar_en.py` kopyasını alır: ad yanıtta İngilizceye, istekte
   Türkçeye döner, yalnız demoda. Kurumda ad gerçek kişidir, çevrilmez.
5. Proje kayıtları **sahada mantıklı** olur: destek birimi işin içeriğinden gelir, tekrar yalnız bilerek ve işaretli olur,
   veride yapılan düzeltme üreticiye de yazılır (hata defteri, İvme demo verisi, 18.12.2026).

