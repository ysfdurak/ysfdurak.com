<!-- bolum: Sunucu, yük ve yayın -->
### İstatistik arşivi yoğun CI gününde saatlik API sınırını kendisi tüketti
**Etiket:** proje=ysfdurak.com · tarih=2026-12-23 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** `araclar/istatistik/arsiv.py` (`depo_topla`, `Ag`); `ysfdurak/istatistik` deposundaki gece koşusu (22 Aralık 2026)
**Ne oldu:** 22 Aralık'ın arşivi üç kez denendi. Sunucunun tetiklediği koşu da elle başlatılan koşu da toplamanın sonunda "API rate limit exceeded for user" ile düştü. Hiçbir şey kaydedilmedi, organik indirme karşılaştırması yapılamadı.
**Kök neden:** Bizim ürettiğimiz klonları ayırmak için betik dün ve bugünün her CI koşusuna ayrı bir "işler" isteği, her commit'e ayrı bir check-runs isteği atıyordu. İstek sayısı depo sayısıyla değil koşu sayısıyla büyüyordu. Portföyde CI'ın yoğun olduğu iki günde 32 depo, kişisel jetonun saatlik 5.000 hakkını aştı. Betik sınıra takılınca en çok 15 dakika bekliyordu; kota daha geç açıldığı için iş boşuna düştü.
**Nasıl yakalandı:** Kullanıcı bir önceki güne göre organik indirmeleri sorunca arşivin son kaydının 21 Aralık'ta kaldığı görüldü, koşunun günlüğü okundu.
**Düzeltme:** Actions iş sayısı ve Workers derlemesi artık commit'in check-runs listesinden (`filter=all`, uygulama `github-actions`, atlanan işler hariç) sayılıyor. Her commit iki gün için bir kez soruluyor. Sınıra takılınca kotanın açılmasına kadar (en çok 25 dk) bekleniyor. Koşu sonunda kaç istek atıldığı yazılıyor.
**Kural:** API'yi döngüyle çağıran betikte istek sayısı koşu ya da kayıt sayısıyla değil, depo ya da commit sayısıyla büyümeli. Yoğun bir günün sayısı testte hesaplanır. Sınıra takılınca bekleme süresi kotanın açılacağı saate göre seçilir, sabit bir değere göre değil.
**Koruma:** `araclar/istatistik/test_arsiv.py` › `IstekSayisi` (yoğun CI gününde koşu başına istek yok, 33 depo ölçeğinde 2.500 isteğin altında) ve `test_sinir_sifirlanana_dek_beklenir_is_suresine_sigar`, her PR'da.
**Türdeş:** `araclar/portfoy/sure.py` (aynı gün düzeltildi, ayrı kayıt); bütün depoları gezen öbür denetimler.
**Anahtar:** rate limit, istatistik arşivi, check-runs, istek sayısı, organik indirme
