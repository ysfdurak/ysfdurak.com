<!-- bolum: Arayüz -->
### Araya eklenen komut şerit menülerini bir sıra kaydırdı
**Etiket:** proje=otopano · tarih=2026-12-26 · ciddiyet=orta · bulan=claude · uygulanir=masaustu
**Nerede:** otopano · Excel eklentisi şeridi; `excel/src/Otoformul.vba` komut listesi ve `MenuGroupsBase`
**Ne oldu:** "Eşleşme düzeltmelerini geri al" komutu komut listesinin 7. sırasına eklendi. Menü grupları komutları adıyla değil listedeki sıra numarasıyla topluyor ("Mantık|6|7" gibi); araya giren komut sonraki bütün komutları bir sıra kaydırdı. "Geri al" Mantık menüsünün başına düştü, EĞER ile "Kelime sayısı" aynı menüde göründü, "Yer imi sil" metin grubuna girdi. Komutların kendisi doğru çalışıyordu; yanlış olan durdukları menüydü. Hata yalnız taslak dala (otopano #33, bb2f663) girdi, yayımlanan sürüme çıkmadı.
**Kök neden:** Grup üyeliği sıra numarasına bağlıydı ve bunu söyleyen bir not yoktu. Şerit sınaması yalnız "komut kaybı var mı, iki dilde aynı mı" diye bakıyordu; hangi komutun hangi menüde durduğunu denetlemiyordu, bu yüzden yeşil kaldı.
**Nasıl yakalandı:** Kullanıcı şeritteki tekrarların azaltılmasını isteyince her menünün komutları tek tek döküldü; Mantık menüsünün başında "Eşleşme düzeltmelerini geri al" görüldü.
**Düzeltme:** Taslak (otopano #33, be6c93c, birleşmedi). Komut ek listenin sonuna alındı; gruplar bir önceki sürümle karşılaştırılıp aynı olduğu doğrulandı, gerçek Excel'de Mantık menüsü kontrol edildi (EĞER, EĞERHATA, Değerleri eşle).
**Kural:** Sıra numarasıyla tanımlı bir listeye yeni öğe yalnız sona eklenir; böyle bir bağımlılık varsa listenin başında yazılı durur. Menü ya da grup üreten kodun sınaması "öğe var mı" ile yetinmez, "öğe doğru grupta mı" diye de bakar.
**Koruma:** otopano `excel/test/ar/serit_kontrol.py` (derleme.yml, her PR'da): her menünün komutları `serit_gruplar.json` ile karşılaştırılır, fark kırmızıdır; aynı komutun iki yerde durması da kırmızıdır. ortak: yok: sıra numaralı grup tanımı yalnız bu eklentide var.
**Türdeş:** Tarayıcı sürümünde menüler sıra numarasıyla kurulmuyor. Öteki projelerde sıra numarasına bağlı grup tanımı aranmadı; açık.
**Anahtar:** şerit, menü kayması, sıra numarası, komut listesi, MenuGroupsBase, Excel eklentisi, Otopano, grup üyeliği
