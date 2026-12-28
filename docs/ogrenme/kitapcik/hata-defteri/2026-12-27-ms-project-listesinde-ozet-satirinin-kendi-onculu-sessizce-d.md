<!-- bolum: Ürün ve iş mantığı -->
### MS Project listesinde özet satırının kendi öncülü sessizce düştü, termin erken çıktı
**Etiket:** proje=termin-olasiligi · tarih=2026-12-27 · ciddiyet=yuksek · bulan=claude · uygulanir=vps
**Nerede:** termin-olasiligi, `src/cekirdek/ice-aktar.ts` (`satirlardanProje`, `baglariYaz`)
**Ne oldu:** Özet satırına verilmiş öncül okunmadan atlandı; alt işler projenin başına kaydı. Gerçek MS Project dosyasında (3PointPlan-example) plan 33,89 yerine 28,83 gün, P85 36,96 yerine 31,59 gün çıktı. En küçük örnek: Hazırlık 4 gün, "Faz 2" özeti (öncülü Hazırlık), altında 3 ve 2 günlük iki iş: 9 yerine 5 gün. Hiçbir uyarı yoktu.
**Kök neden:** Özet satırı "iş sayılmaz" diye `return` ile geçiliyordu ve bağları o satırla birlikte atılıyordu. Yalnız ters yön (özetin ÖNCÜL olarak anılması) düşünülmüş ve sınanmıştı; örnek dosya elle yazıldığı için özetin kendi öncülü hiç denenmemişti.
**Nasıl yakalandı:** Zor veri turu (27 Aralık 2026): gerçek MS Project dosyası (rpbouman/open-msp-viewer 3PointPlan-example.xml), özet öncülünü alt işlere uygulayan bağımsız CPM hesabı ve dosyanın kendi yazdığı proje süresiyle (33,6 gün) karşılaştırma.
**Düzeltme:** termin-olasiligi #66: özet satırının öncülü altındaki işlere miras kalır (iç içe özet, özetten özete, beklemeli bağ dahil); önizleme ve MCP notu kaç özet bağının kaç işe dağıtıldığını yazar.
**Kural:** İçe aktarmada bir satır "iş değil" diye atlanıyorsa o satırın taşıdığı bağ, tarih ve kısıt da atlanmış olur: atlanan satırın bilgisi ya başka satıra aktarılır ya da adıyla bildirilir (K5: okunamayan ya da atlanan parça "yok" sonucu doğurmaz). İçe aktarma gerçek kaynak programın dosyasıyla ve o programın yazdığı sonuçla karşılaştırılarak sınanır.
**Koruma:** termin-olasiligi `tests/bag-turleri.test.ts` (CI'da `npm test`); "özet satırının öncülü alt işlerine miras kalır" testi düzeltmesiz kodda kırmızı (beklenen 9, gelen 5). ortak: yok: kural MS Project listesi okuyan tek projeye özgü.
**Türdeş:** Depoda satır atlayan öteki yerler (boş satır, iptal satır) arandı: ikisi de sayıyla bildiriliyor, bağ taşımıyor. Portföyde MS Project ya da hiyerarşik plan dosyası okuyan başka proje aranmadı (başka depoya bakılmadı).
**Anahtar:** MS Project, özet satırı, summary task, öncül, predecessor, miras, içe aktarma, termin erken, iyimser yanlış
