# Video İş Etüdü tanıtımı: kaynak

Ekran görüntüleri, 34 sn'lik tanıtım ve 10 sn'lik döngü bu klasörden yeniden üretilir. Ölçümler gerçektir (kargo ayrıştırma: 5 çevrim, 18 ölçüm; tekstil masası: 40 gözlem). Ham video depoda yoktur; `kareler/` ekranda görünen dört gerçek kareyi (yüz bulanık) taşır. İlk, iş örneklemesi ve son sahne yayındaki mp4'ten alınır.

Arayüz değişince (betikler `/home/claude/vv` çalışma klasörünü ve 8765'te sunulan `video-zaman-etudu/Web`'i bekler; kareleri `k/` altına png olarak koy):

1. `node veri.mjs`: etütleri yeni sürümün kayıt biçimiyle yazar (`v_tr.json`, `v_en.json`).
2. `kargo.mp4`: kareler `adım kartı` ve `5,9 sn` anlarında görünecek biçimde birleştirilir (anlar `veri.mjs` içinde).
3. `python3 cek.py tr|en 1|2` geniş, `python3 cekdar.py tr|en 2` dar ekranları çeker.
4. `tr.html` / `en.html` sahneleri, `film.py <dil> snap <sn,…>` kontrol kareleri, `film.py <dil> full [sahne]` sahne dosyaları; ses `../muzik.py`.
5. `python3 dongu.py tr|en` kısa döngü.
6. `python3 rehcek.py tr|en`: rehber yazılarındaki demo görüntüleri (`public/img/rehber/*/vze-*.webp`). Takt 6 sn girilir; sayılar değişirse yazılardaki `alt` ve açıklama da değişir.

Sayılar değişirse (`4,955 sn`, `%124`, `727`) html'deki metinleri ve `projects.ts` açıklamalarını da güncelle.
