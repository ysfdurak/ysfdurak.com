# İkinci katman denemesi: Duruş'un 15 Aralık sürümü (0669c4f)

Üç ajan, kullanıcının itirazlarını bilmeden eski sürüme baktı. Puan, Duruş sohbetinde çıkan 14 yargı itirazına göre verildi
(9'unu kullanıcı söyledi, 5'i konuşmada önerilip kabul edildi). Bilek/boyun simgesi itirazı sayılmadı: o çizimler eski sürümde yoktu.

| İtiraz | Göz | Kaynak | İş kartı | Sonuç |
|---|---|---|---|---|
| RULA ayaktaki/hareketli işe uygulanıyor, iş türü sorulmuyor | ✓ | | ✓ | buldu |
| Ekran açıklama ve bölümle dolu | ✓ | | ✓ | buldu |
| Adım adım ilerlemiyor | ✓ | | | buldu |
| Formda skala yok, basılı form düzeninde değil | | skala | | yarım |
| KIM duruşu resmî formdaki gibi çizimli değil | ✓ | ✓ | ✓ | buldu |
| Rotasyon ve maliyet gereksiz | ✓ | | rotasyon | buldu |
| Eski ve tekrar yöntemler | ✓ | | | buldu |
| Rehber karışık | | | | kaçırdı (göz ajanı beğendi) |
| Sayaçlar, CSV/JSON gereksiz | ✓ | | ✓ | buldu |
| Örnekler yalnız depo | ✓ | | ✓ | buldu |
| Tek işyerinde seçici gereksiz | | | | kaçırdı |
| Telefonda saha kullanımına uygun değil | uzunluk, örtme | | ✓ | yarım (8 sekme söylenmedi) |
| Boş Nordik "şikâyet yok" sayılıyor | ✓ | ✓ | | buldu |
| NIOSH ölçü çizimleri formda yok | ekranda | | | yarım |

**9 tam, 3 yarım, 2 kaçan.** Sınırları: göz ajanına verilen soruların bir kısmı bu itirazlardan türetilmişti, yani oran başka projede
daha düşük çıkabilir. Puanı kör bir hakem değil, oturumu yürüten Claude verdi.

Etkisiz alan testi (her alanı değiştir, sonuç değişiyor mu) itirazların hiçbirini bulmadı: formlardaki alanların neredeyse hepsi sonucu
değiştiriyor. Fazlalık alanlarda değil bölümlerdeydi. Standart adım yapılmadı.

2.0.1'de yeniden üretilen yeni ciddi bulgular: OCRA'da sağ kol kaydının üstüne sol kol yazılıyor; tek açı girilince eksik açı uyarısı
olmadan Excel raporu iniyor; örnek değerle alınan raporda "örnek" yazmıyor. Öbür bulgular yeni sürümde tek tek denenmedi.
