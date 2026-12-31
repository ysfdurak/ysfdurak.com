<!-- bolum: Claude'un çalışma ortamı -->
### Toplu süre sınırı betiği Pusula'nın yük testini çalışmaz hâle getirdi
**Etiket:** proje=pusula-is-takip · tarih=2026-12-30 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** pusula-is-takip · `.github/workflows/yuk-testi.yml` `yuk` işi
**Ne oldu:** Bütün işlere süre sınırı yazan betik, sınırı ifadeyle yazılmış (`${{ … }}`) işe ikinci bir `timeout-minutes` ekledi. GitHub aynı anahtarı iki kez gören iş akışını hiç başlatmıyor; gece testi koşmayacaktı.
**Kök neden:** Betik yalnız rakamla yazılmış sınırı tanıyordu. PR'da bozuk iş akışı kırmızı bir iş olarak görünmez, hiç görünmez; bu yüzden PR yeşil sayılıp birleşti.
**Nasıl yakalandı:** Süre raporuna aynı gün eklenen "ana dalda kırmızı kalan koşular" bölümü ilk koşusunda yazdı; gece testinden önce düzeltildi.
**Düzeltme:** İkinci satır silindi. Bütün depoların iş akışları `actionlint` ile denetlendi.
**Kural:** İş akışlarını toplu değiştiren betikten sonra her dosya `actionlint` ile denetlenir; YAML'ın okunması yetmez, çünkü çoğu okuyucu yinelenen anahtarı sessizce kabul eder.
**Koruma:** ortak: `araclar/guvenlik/tara.py` `actions-sure-siniri` ("iki kez yazılmış"); `araclar/portfoy/sure.py` `kirmizi_kalan`.
**Türdeş:** Klonu olan bütün depoların iş akışları tarandı; başka örnek yok.
**Anahtar:** actionlint, timeout-minutes, yinelenen anahtar, iş akışı başlamıyor, toplu betik
