# Sorgu Haritası: yabancı göz raporu

Aday listesidir; arıza ya da karar değildir. 19 görüntünün hepsi açıldı, yalnız görüntüye bakıldı. Klasör tarama, Power BI tarafı, açılır bölümler (şema, kural ayarları, karşılaştırma), "Neyi etkiliyor?" ve kutuya dokununca açılan ayrıntı görüntülerde yok.

İlk izlenim: Boş ekranda ne isteneceği belli (SQL yapıştır, Haritayı çıkar). "Bu sorgu 6 tablodan ..." cümlesi ve risk kartlarının dili çok açık.

1. **"Anlamı değiştirmez" denen toplu düzeltme sonucu değiştiriyor** · pc-risks-1/-2, tel-risks-1/-2
   - Gördüğüm: "Önerileri SQL'e uygula (2)" yanında "Öneriler yalnız anlamı değiştirmeyen mekanik yeniden yazımlardır" yazıyor. İkinin biri BETWEEN düzeltmesi: 31 Ekim'i '< 2026-11-01' ile tam içine alıyor. Kartın kendisi de "son günün verisi eksik gelir" diyor.
   - Etkisi: Kullanıcı sayı değişmeyecek sanıp uygular, raporda hata sayısı artar.
   - Öneri: İki tür ayrılsın: "sonuç aynı, daha hızlı" ve "sonucu düzeltir, sayı değişebilir"; ikincisi toplu uygulamaya girmesin ya da onay istesin.
   - Güven: yüksek. YEAR() düzeltmesi gerçekten aynı sonucu verir; sorun yalnız BETWEEN.

2. **Sütun kökeninde sayım ve dönüşüm "doğrudan" görünüyor** · pc-/tel-lineage-1, pc-sql
   - Gördüğüm: toplanan_satir "doğrudan" etiketli, oysa SQL'de COUNT(*); gun da "doğrudan", oysa CAST(bitis_zamani AS date).
   - Etkisi: Devralan kişi bu sütunların tabloda hazır durduğunu sanır; kökeni görmek için gelinen ekranda en kritik bilgi kaçar.
   - Öneri: Etiket zincirdeki en güçlü işlemi göstersin: "sayım", "dönüşüm".
   - Güven: yüksek (görünen), orta (etiket yalnız son adımı anlatıyor olabilir; öyleyse yazılmalı).

3. **Risk sayısı üç yerde farklı** · pc-map, tel-map-1, pc-risks-1/-2
   - Gördüğüm: Özet "1 yüksek, 5 orta" = 6; sekmede 7; haritadaki rozetlerin toplamı 6. hedefler kutusunda 1 yazıyor ama Riskler'de o kutuya bağlı iki kart var (Yüksek ve Bilgi).
   - Etkisi: "Biri nerede?" sorusu doğuyor.
   - Öneri: Özete "1 bilgi" eklensin ya da sekme de yalnız 6 desin; rozet kuralı aynı olsun.
   - Güven: yüksek. Fark "Bilgi" düzeyinin kimi yerde sayılmamasından.

4. **Başlık cümlesi hiçbir yere gitmeyen tabloyu da sayıyor** · pc-map, pc-risks-2
   - Gördüğüm: "6 tablodan 4 CTE üzerinden 8 sütun üretiyor". Haritada gecen_yil Sonuç'a bağlı değil; personel_vardiya'nın da hiçbir sütunu kullanılmıyor.
   - Etkisi: Cümle, ölü parçaları sonucu besliyormuş gibi anlatıyor; ayrıntı ancak Riskler'de.
   - Öneri: "6 tablo okuyor; 2'si sonuca sütun vermiyor". Haritada bağlantısız kutu soluk ya da "kullanılmıyor" etiketli olsun.
   - Güven: yüksek.

5. **Harita çiziminin anahtarı yok** · pc-map
   - Gördüğüm: Rozet sayılarının risk olduğu, kahverengi/kırmızı farkı, kesikli çizginin LEFT, düz çizginin INNER olduğu yazmıyor. toplama'dan gelen çizgide etiket hiç yok. Join etiketleri birbirine yakın, hangi oka ait olduğu zor seçiliyor.
   - Etkisi: Yazısız bakan, 1'leri adet ya da sıra sanır.
   - Öneri: Altına tek satır anahtar; ana tabloya "başlangıç"; etiket kaynağa yakın konsun.
   - Güven: yüksek.

6. **Sonuç geldikten sonra giriş kutusu ekranı tutmaya devam ediyor** · tel-map/-lineage/-risks/-sql/-doc-1, pc-map
   - Gördüğüm: Beş sekmenin beşinde de üst kısım aynı; telefonda sekmeler yaklaşık 1.010 piksel aşağıda. Bilgisayarda sol yarı büyük ölçüde boş.
   - Etkisi: Her bakışta uzun kaydırma; yanıt ikinci planda.
   - Öneri: Analizden sonra kutu "Örnek sorgu · Düzenle" satırına katlansın.
   - Güven: yüksek.

7. **SQL iki yerde, ikisi de riski göstermiyor** · pc-sql, tel-sql-1
   - Gördüğüm: SQL sekmesi üstteki kutunun renkli ve numaralı hâli. Riskler "satır 10, 11, 20" diyor ama bu satırlarda hiçbir işaret yok.
   - Etkisi: Sekme tek başına pek iş görmüyor.
   - Öneri: Riskli satırın yanına renkli işaret ve kısa not konsun ya da sekme kaldırılıp satır bağlantısı üst kutuya gitsin.
   - Güven: orta. "satır 48" bağlantısına basınca satır vurgulanıyor olabilir.

8. **Vaat Power BI'a kadar gidiyor, ekranda izi yok** · pc-boş, pc-map
   - Gördüğüm: Tanıtım ölçü ve rapor görseli etkisini vadediyor. Kutuda yalnız SQL, dosya ve "Klasör tara" var; örnek sorguda Power BI'a dair bir şey yok.
   - Etkisi: Bu özellik için gelen nereden başlayacağını bulamaz.
   - Öneri: "Klasör tara" altına ne seçileceği (SQL ve Power BI proje klasörü) yazılsın; bir de "Örnek klasörü aç" konsun.
   - Güven: orta. Klasör tarama ekranını görmedim.

9. **"Kalite puanı 43/100" açıklamasız** · pc-/tel-map, özet satırı
   - Gördüğüm: Kırmızı puan beş sekmede de üstte; neye göre düştüğü ya da iyi sınırın ne olduğu yok. Belgenin görünen kısmında da geçmiyor.
   - Etkisi: Yöneticiye gösterilince tartışma puana döner; asıl bilgi "1 yüksek risk".
   - Öneri: Puan kalksın ya da dokununca hesabı açılsın.
   - Güven: orta. Puan tıklanabilir olabilir, belli değil.

10. **Belge önizlemesi ham işaretlerle** · pc-doc, tel-doc-1/-2
    - Gördüğüm: Önizlemede #, **, |---| işaretleri; ana düğme "Markdown indir". Tablolar telefonda okunmuyor.
    - Etkisi: Belgenin vaadi "devralan kişiye verilebilir"; o kişi yazılımcı değilse bozuk sanır.
    - Öneri: Önizleme biçimlenmiş görünsün; yanına yazdır/PDF ya da Word eklensin.
    - Güven: yüksek (görünüm), orta (hedef kitle).

11. **Tek örnek, o da depo raporu** · tüm ekranlar
    - Gördüğüm: Yıldız Ev & Yaşam depo performansı; wms, toplama, vardiya, depo sözcükleri. "toplama" hem ürün toplama hem matematik toplaması olarak okunabiliyor.
    - Etkisi: Araç her SQL kullanan için; başka sektörden gelen önce alan sözcüğünü çözüyor.
    - Öneri: Varsayılan örnek satış ve müşteri siparişi olsun, depo ikinci örnek kalsın.
    - Güven: orta.

12. **Telefonda taşma ve küçük hedefler** · tel-boş, tel-*-1, tel-risks-*
    - Gördüğüm: "Belge" sekmesi kesik; diyalekt kutusu ve SQL alanı kartın sağ kenarına dayanıyor; yer tutucu metin yarım; "Yoksay" küçük gri yazı, düğmeye benzemiyor; geri bildirim düğmesi altbilgi bağlantısıyla aynı satıra sıkışmış.
    - Etkisi: Parmakla ya da eldivenle "Yoksay" ve kesik sekme zor. Asıl kullanım masa başı olduğundan önemi sınırlı.
    - Öneri: Kutulara sağ boşluk, sekmeler iki satır, "Yoksay" en az 44 piksel yükseklikte düğme.
    - Güven: yüksek.

Ufak: hiçbir şey yapıştırılmadan "Kendiliğinden · SQL Server (T-SQL)" yazıyor; tanınmış gibi duruyor (pc-boş). "20 ms" süresi kullanıcıya bir şey demiyor.
