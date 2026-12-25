<!-- bolum: Belge ve içerik doğruluğu -->
### Tek dosyalı sürümleri dolaşan tarayıcı organik indirme sayıldı
**Etiket:** proje=ysfdurak.com · tarih=2026-12-26 · ciddiyet=orta · bulan=claude · uygulanir=vps
**Nerede:** `araclar/istatistik/arsiv.py` › `toplu_release` (istatistik arşivi, RAPOR.md “Release organik” sütunu)
**Ne oldu:** 22–24 Aralık arasında Video Zaman Etüdü’nün dört ayrı sürümünün zip’i birden indi (2.7.1, 2.7.2, 2.7.5, 2.8.0). Rapor bunları organik yazdı: 14 → 17. Aynı günlerde bir tarayıcı 18 deponun bütün sürümlerini dolaşmıştı; öteki depolarda bu “toplu” sayıldı.
**Kök neden:** Toplu kuralı yalnız sürümün içine bakıyordu (bütün dosyalar SHA256SUMS ile birlikte birer kez). Tek dosyalı sürümde bu örüntü görülemediği için “dokunulmaz” denmişti; sürümler arası örüntüye (aynı aralıkta birçok eski sürüm) bakılmıyordu.
**Nasıl yakalandı:** Kullanıcı organik indirmeyi düne göre sordu; artan iki depodan birinde inen dosyaların eski sürümler olduğu anlık kayıtların farkından görüldü.
**Düzeltme:** `tek_dosya_taramasi`: iki arşiv kaydı arasında en az üç ayrı tek dosyalı sürüm indiyse her sürümdeki ortak artış toplu sayılır, fazlası organik kalır. Gerçek arşivde Video Zaman Etüdü organiği 17 → 13.
**Kural:** Organik sayacı bir örüntüyü “ayırt edilemez” diye dışarıda bırakıyorsa, aynı tarayıcının o depoda bıraktığı başka iz aranır. Kullanıcı son sürümü indirir; birçok eski sürümün birden inmesi kullanıcı değildir.
**Koruma:** `araclar/istatistik/test_arsiv.py` › `TekDosyaliSurumTaramasi` (altı test; CI’da `python3 -m unittest`). ortak: yok: kural yalnız bu aracın hesabında.
**Türdeş:** Tek dosyalı sürüm yayımlayan öteki depolara gerçek arşivle bakıldı: sorgu-haritasi (.vsix çok dosyalı sürümün içinde, sürüm içi kural yakalıyor), ShiftFlow (zip + sha256, sürüm içi kural yakalıyor), ivme-oneri-kaizen (organik 17, bu kuralla değişmedi; arşivden önceki indirmeler karşılaştırılamıyor). Paket tarafında aynı boşluk yok (gün bazlı kural).
**Anahtar:** istatistik arşivi, organik indirme, toplu, tarayıcı, Release, tek dosyalı sürüm, Video Zaman Etüdü
