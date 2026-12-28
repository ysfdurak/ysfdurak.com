<!-- bolum: Ürün ve iş mantığı -->
### Farklı hızda bozulan ekipmanlar rastgele arızayı aşınma gösteriyordu
**Etiket:** proje=nabiz-analiz · tarih=2026-12-28 · ciddiyet=yuksek · bulan=claude · uygulanir=vps
**Nerede:** `analiz/guvenilirlik.py` › `guc_yasasi_tahmin`
**Ne oldu:** Aynı tipteki ekipmanların yarısı 2 kat sık bozuluyor ve bakım araları farklıysa (40 ve 20 gün) rastgele arıza benzetimde %38 oranında "aşınma" ya da "erken dönem" çıkıyordu; kabul edilen oran %10. Veri arttıkça hata büyüyordu. Örnek veride sınıf değişmedi.
**Kök neden:** Bütün ekipmanların döngüleri tek bir arıza hızıyla modelleniyordu. Kaynak (Crow) sistemlerin aynı koşulda olmasını şart koşuyor; bu varsayım belgede ve testte yoktu. Benzetim testleri de veriyi hep aynı hızla üretiyordu.
**Nasıl yakalandı:** Yayımlanmış çözülmüş örneklerle kıyas yapılırken kaynaktaki varsayım okundu ve varsayımın bozulduğu veri üretildi.
**Düzeltme:** Güven aralığı, profil aralığı ile Crow'un koşullu aralığının birleşimi oldu; sınıf ancak ikisi aynı şeyi söylerse verilir. Yanlış oran %5. Bedeli: 30 döngüde gerçek aşınmayı yakalama %84'ten %79'a indi. nabiz-analiz 0.2.1 (PR #38).
**Kural:** Bir yöntem kaynaktan alınırken varsayımları da yazılır ve her varsayımın bozulduğu veriyle yanlış alarm oranı ölçülür. Yalnız kendi varsayımına uyan veriyle geçen benzetim kanıt sayılmaz.
**Koruma:** `tests/test_kaynak_ornekleri.py` › `test_farkli_hizda_bozulan_ekipman_yanlis_sinif_vermez`, her PR'da; eski kodda kırmızı.
**Türdeş:** Nabız ve Arıza Defteri kodunda arandı: ikisi de β hesaplamıyor, Nabız gelen sonucu gösteriyor. Kesit İstatistik NIST onaylı veriyle sınandı, fark yok. Termin Olasılığı da işleri bağımsız sayıyor; bu sınır belgede yazılıydı, ayar fikri olarak açıldı.
**Anahtar:** Crow-AMSAA, varsayım, güven aralığı, karışık ekipman, yanlış alarm, β
