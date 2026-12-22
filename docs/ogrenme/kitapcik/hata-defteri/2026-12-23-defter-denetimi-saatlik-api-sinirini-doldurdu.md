<!-- bolum: Sunucu, yük ve yayın -->
### Defter denetimi saatlik API sınırını doldurdu, CodeQL kırmızıya döndü
**Etiket:** proje=ysfdurak.com · tarih=2026-12-23 · ciddiyet=orta · bulan=ci-test · uygulanir=hepsi
**Nerede:** `tools/hata_defteri_canli.py`, Site kontrolü iş akışındaki `defter-depolar` işi.
**Ne oldu:** ysfdurak.com#577 ve #589'da CodeQL işleri "API rate limit exceeded for installation" ile düştü. Kodda hata yoktu; yeniden başlatmak da sınır dolu kaldıkça işe yaramıyordu.
**Kök neden:** Denetim, düzeltmesi yazılı her PR'ın durumunu ayrı istekle soruyordu: koşu başına 179 istek. Paralel oturumlar saatte 9 koşu başlatınca yaklaşık 1600 istek oluyor, iş akışlarının ortak sınırı ise depo başına saatte 1000.
**Nasıl yakalandı:** CodeQL günlüğündeki hata iletisi, sonra isteklerin sayılması.
**Düzeltme:** Bütün PR durumları tek GraphQL sorgusunda 100'erli alınıyor; sorgu başarısızsa eski yol çalışıyor.
**Kural:** CI'da kayıt sayısıyla büyüyen API isteği döngü içinde atılmaz, toplu sorguyla alınır. Sınır depo başınadır: bir iş ötekinin hakkını tüketir.
**Koruma:** `tools/test_hata_defteri_canli.py` beş atıfın tek sorguda alındığını ve sonrasında ağa çıkılmadığını denetler.
**Türdeş:** En çok koşan IndexNow ve Ölçüm sağlığı iş akışlarına bakıldı, döngüde GitHub API isteği yok. Haftalık ve gecelik işler ölçülmedi.
**Anahtar:** API sınırı, rate limit, CodeQL, GraphQL
