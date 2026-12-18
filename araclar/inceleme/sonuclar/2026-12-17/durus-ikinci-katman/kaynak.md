# Yöntem-kaynak karşılaştırması: bulgular (17)

**Kısıtlar**
- Web bütçesi (20/20) bitti. Resmî metni okunan: KIM-LHC formu (BAuA), NIOSH 94-110 (2021), REBA formu, RULA sayfası (kısmen).
- OKUNAMAYAN: KIM itme-çekme 2019 formu, OWAS, OCRA, Nordik özgün formları. Bunlardaki bulgular genel alan bilgisine dayanır ve güveni buna göre düşürüldü; KIM itme-çekme puan tabloları DOĞRULANMADI.
- Sıra kuralına tam uyulmadı: beş formun giriş ekranı metni beklenen.md yazılmadan önce okundu.

**Kaynaklar**
- [KIM-LHC formu] https://www.baua.de/DE/Themen/Arbeitsgestaltung/Gefaehrdungsbeurteilung/Leitmerkmalmethode/pdf/LMM-Heben-Halten-Tragen.pdf?__blob=publicationFile&v=1
- [NIOSH] https://stacks.cdc.gov/view/cdc/110725/cdc_110725_DS1.pdf
- [REBA] https://ergo-plus.com/wp-content/uploads/REBA.pdf
- [RULA] https://www.ergo.human.cornell.edu/ahRULA.html
- [OWAS, okunmadı] https://pmc.ncbi.nlm.nih.gov/articles/PMC5546841
- [OCRA, okunmadı] https://osha.europa.eu/cs/themes/musculoskeletal-disorders/practical-tools-musculoskeletal-disorders/ocra-checklist
- [Nordik, yalnız künye] https://pubmed.ncbi.nlm.nih.gov/15676628/

## Önemli
1. **Ölçüm yokken Excel "Önemsiz risk, önlem gerekmiyor" yazıyor**
   - Nerede: #posture, #pXl (örnek kare ve görüntüsüz giriş); cikti-durus-1/2.png.
   - Kanıt: Ekranda üç yöntem "Henüz ölçüm yok" derken Excel'de altı açı "—", REBA 1, RULA 1 "Kabul edilebilir", OWAS AC1. Fotoğrafta kişi belirgin eğik. İki girişte de yeniden üretildi.
   - Etki: Yapılmamış değerlendirme, imza alanı olan temiz bir belgeye dönüşüyor.
   - Öneri: Ölçüm yoksa Excel'i #tasks formlarındaki gibi engelle ya da sonuçsuz boş form ver. Kaynak: [REBA] (puan, adımlar doldurularak bulunur).
   - Güven: yüksek.
2. **Doldurulmamış Nordik anketi yeşil "Şikâyet bildirilmedi" sonucu veriyor**
   - Nerede: #tasks, Nordik; Excel'i de boşken iniyor.
   - Kanıt: Form açılır açılmaz "0 bölge · Hiçbir bölgede şikâyet yok". Yalnız onay kutusu var, "Hayır" yanıtı yok.
   - Etki: Sorulmamış soru "şikâyet yok" sayılıyor; bölge özetini düşürebilir.
   - Öneri: Her soruya Hayır/Evet; yanıt bitene dek "Bilgi eksik". Kaynak: [Nordik].
   - Güven: davranış yüksek, özgün formun Hayır/Evet düzeni orta.
3. **Tek açıyla puan veriliyor, eksik açı uyarısı Excel'e geçmiyor**
   - Nerede: #posture, görüntüsüz giriş.
   - Kanıt: Yalnız gövde 40° girilince REBA 1 "Önlem gerekmiyor". Ekranda "Eksik açı… nötr sayıldı" notu var; Excel'de ve üst kutuda yok.
   - Etki: Eksik veri en düşük sonuca dönüşüyor, okuyan bunu bilmiyor.
   - Öneri: Eksik açıda "eksik/geçici" etiketi; uyarıyı Excel'e yaz. Kaynak: [REBA] (boyun, gövde, bacak, kollar, bilek ayrı adımlardır).
   - Güven: yüksek.
4. **Örnek değerlerle alınan Excel'de "örnek" damgası yok**
   - Nerede: NIOSH, KIM, OCRA; cikti-niosh/kim19/ocra.
   - Kanıt: Ekranda sarı alan ve "Örnek değer" yazısı var, inen dosyada hiçbir iz yok.
   - Etki: Deneme çıktısı gerçek kayıt sanılabilir. KIM formu işin iyi bilinmemesi hâlinde değerlendirme yapılmamasını ister. Kaynak: [KIM-LHC formu].
   - Öneri: Excel'in başlığına "ÖRNEK VERİ" yaz.
   - Güven: yüksek.
5. **NIOSH varış noktasını hesaba katmıyor**
   - Nerede: #tasks, NIOSH.
   - Kanıt: H, V, A yalnız başlangıçta soruluyor; "varışta belirgin kontrol var mı" sorusu yok. Kılavuz bu durumda iki uçta RWL hesaplatıp düşüğünü aldırır. Kaynak: [NIOSH].
   - Etki: Rafa dikkatli yerleştirme gibi işlerde LI olduğundan düşük çıkabilir.
   - Öneri: Kontrol sorusu ve koşullu varış H/V/A alanları.
   - Güven: yüksek.
6. **NIOSH uygulanabilirlik sınırları eksik ve denetlenmiyor**
   - Nerede: NIOSH formu ve yöntem kartı.
   - Kanıt: Kart tek el, oturma, dengesiz zemin, itme-çekme ve taşımayı sayıyor. Eksik: 8 saat üstü, diz çökme, dar alan, dengesiz yük, kürek/el arabası, hızlı hareket, ortam koşulları. Form hiçbirini sormuyor. Kaynak: [NIOSH].
   - Etki: Yöntemin geçersiz olduğu işte de yeşil sonuç alınabilir.
   - Öneri: Başa kısa "bu iş uygun mu" denetimi; uymuyorsa başka yönteme yönlendir.
   - Güven: yüksek.
7. **KIM kaldırma, kapsam dışı yükü puanlıyor**
   - Kanıt: 2 kg girilince uyarısız 31,5 "Hafif-orta artmış yük". Form 3 kg ve üstü içindir. Kaynak: [KIM-LHC formu].
   - Etki: Hafif parça işinde yanlış yöntem ve yanlış puan.
   - Öneri: 3 kg altında sonuç verme; KIM-MHO ya da OCRA'ya yönlendir.
   - Güven: yüksek.
8. **KIM duruş seçimi uygulama içinde yapılamıyor**
   - Nerede: KIM kaldırma, Duruş ağırlığı.
   - Kanıt: Seçenekler "Sol blok 2. satır · 3" biçiminde; şekil yok, Almanca PDF açmak gerekiyor. Uygulama bunu telif gerekçesiyle açıklıyor. Excel'de de yalnız satır adı kalıyor. Kaynak: [KIM-LHC formu] (piktogram çiftleri).
   - Etki: 0-20 puanlık ana gösterge kolayca yanlış seçilir; çıktı tek başına denetlenemez.
   - Öneri: Özgün çizimler üret ya da BAuA'dan izin iste; çıktıya form bağlantısını ekle.
   - Güven: yüksek.
9. **KIM "Çalışma alanı" ölçütlerinin bir kısmı eksik**
   - Kanıt: Formda yükün tam (+1) / çok tam (+2) konumlandırılması, ayakta duruş güvenliği ve zemin kirliliği de var; uygulamada yok. Eldiven de kavrama seçeneklerinde anılmıyor. Kaynak: [KIM-LHC formu].
   - Etki: Hassas yerleştirmeli işte 1-2 puan atlanır, zaman puanıyla çarpılınca bant değişebilir.
   - Öneri: Seçenek metinlerini tamamla.
   - Güven: yüksek.

## Orta
10. **KIM-BM uyarısı eksik**
    - Kanıt: 5 m üstü taşıma ile "elverişsiz alan" birlikte seçildi; önerilerde KIM-BM geçmedi. Form bu durumda da vücut hareketi değerlendirmesi ister; uygulama yalnız 10 m üstünü sabit notta anıyor. Kaynak: [KIM-LHC formu].
    - Etki: Gerekli ikinci değerlendirme atlanır.
    - Öneri: İki koşula bağlı sonuç uyarısı.
    - Güven: yüksek.
11. **KIM başlığında süre alanları yok**
    - Kanıt: Formdaki iş günü süresi ve alt faaliyet süresi ekranda da Excel'de de yok. (Değerlendiren Excel'in sonunda var.) Kaynak: [KIM-LHC formu].
    - Etki: Günlük sayının hangi süreye ait olduğu çıktıda görünmez.
    - Öneri: İki süreyi Genel bilgiler'e ekle.
    - Güven: yüksek.
12. **Çıktıda skala tablosu yok ya da yetersiz**
    - Nerede: Bütün Excel'ler.
    - Kanıt: Duruş ve NIOSH çıktısında hiç skala yok; KIM ve OCRA'da yalnız tek satır sınır. KIM formu dört aralığı zorlanma düzeyi, olası sağlık sonucu ve önlemle verir. Kaynak: [KIM-LHC formu], [REBA].
    - Etki: Çıktıyı alan kişi puanın yerini göremez.
    - Öneri: Geçerli aralığı işaretli küçük skala tablosu.
    - Güven: yüksek.
13. **Yöntem kartlarındaki skalalar eksik**
    - Kanıt: REBA kartı 2-3'ten başlıyor (1 yok); OWAS kartında AC2 yok; OCRA kartı ">14" ile bitiyor, sonuç ekranı 22,5 sınırını ayrıca gösteriyor. Kaynak: [REBA].
    - Etki: Uygulamanın verdiği AC2 ya da REBA 1 kartta bulunamaz.
    - Öneri: Kartı ve sonucu aynı tanımdan üret.
    - Güven: yüksek.
14. **NIOSH "1-2 / 2-3" aralıkları kaynağa atfedilmeden veriliyor**
    - Kanıt: Kılavuz 1 ve 3 eşiklerini anlatır; 2 sınırı uygulamanın kartında var. LI 1,30 ve 2,61 aynı "Artmış risk" adını alıyor. Kaynak: [NIOSH].
    - Etki: Kullanıcı 2 sınırını resmî sanabilir.
    - Öneri: "Uygulamanın ara sınıfı" diye belirt ya da kaynağını yaz.
    - Güven: orta (2 sınırı başka yayında bulunabilir).
15. **Nordik formunda vücut şekli, taraf ve kişi bilgileri yok**
    - Kanıt: Dokuz bölge listesi var; şekil, omuz/dirsek/bilekte sağ-sol, yaş, cinsiyet, haftalık saat yok. Borg sorusu "Ek bilgiler"de ek olarak duruyor. 7 gün tek başına işaretlenince sonuç 12 ayı da "Boyun" yazıyor, kutu ise boş kalıyor. Kaynak: [Nordik].
    - Etki: Bölge sınırı kişiye göre değişir, tek taraflı yük görünmez, girdi ile sonuç çelişir.
    - Öneri: Özgün çizim, taraf seçimi, 7 gün seçilince 12 ayı da işaretle.
    - Güven: eksikler ve çelişki yüksek, özgün formla fark orta.
16. **OCRA klasik sürüm; güncel sürüm yok ve kollar yan yana görünmüyor**
    - Kanıt: Uygulama 2011 sürümünün bulunmadığını açıkça yazıyor. Her kayıtta tek kol var, Excel'de de öyle. Örnek: toparlanma 4, sonuç 6,7 "Ek önlem gerekmez". Kaynak: [OCRA].
    - Etki: Güncel sürümle yapılmış değerlendirmeyle karşılaştırılamaz; bir kolun unutulması fark edilmez.
    - Öneri: Güncel sürümü seçenek olarak ekle; sağ/sol tek çıktıda.
    - Güven: sürüm yokluğu yüksek, basılı form düzeni orta.

## Düşük
17. **Duruş ekranı kavramayı "iyi", yükü 0 kg, bacakları "dengeli" varsayıyor**
    - Kanıt: Alanlar seçili geliyor, dokunulmasa da çıktıya gözlem gibi yazılıyor. Ekranda genel bir uyarı var. Kaynak: [REBA] (yük ve kavrama ayrı adım).
    - Etki: Gözlenmemiş bilgi en iyi değerle puanlanır.
    - Öneri: "— seç —" ile başlat.
    - Güven: yüksek.

## Uyumlu bulunanlar
- KIM-LHC: denenen yük puanları (2, 12, 20 kg), zaman puanları (220 adet: 3,5; üst sınır 10), 20/50/100 sınırları, ek duruş puanının 6 sınırı ve sağ blokta KIM-ABP uyarısı formla uyuşuyor; 2019 düzeni kullanılıyor, kadın/erkek ayrı.
- NIOSH, KIM ve OCRA boş formda sonuç vermiyor, Excel indirmiyor.
- REBA ve RULA ara puanları gösteriyor; denenen REBA örnekleri tutarlı. Kullanım yeri önerileri genel olarak yerinde.
- NIOSH 2021 düzeltmesi denklemi değiştirmedi; "1991" ifadesi geçersiz sürüm demek değil.
