<!-- bolum: Ürün ve iş mantığı -->
### Dönemde 100.000'den çok kayıt olunca özet, Pareto ve pano yalnız en yeni 100.000 kaydı saydı
**Etiket:** proje=ariza-defteri · tarih=2026-12-27 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** ariza-defteri, server/store.js (kayitlar), server/servis.js (ozet, pano, bulgular, ekipman kartı), server/toplu.js (gercekUretimTamamla)
**Ne oldu:** 90 günde 166.748 kayıt varken /v1/ozet toplam arızayı 29.334 yerine 17.610, duruşu 5.800.047 yerine 3.588.991 dk gösterdi; 300 ekipmanın 300'ünde sayı yanlıştı, yanıtta kesildiğini söyleyen alan yoktu.
**Kök neden:** Depo katmanındaki liste işlevi "güvenlik" için sessiz LIMIT 100000 taşıyordu; özetler veritabanında değil bu listeden hesaplanıyordu ve çağıranlar sınırı bilmiyordu.
**Nasıl yakalandı:** Zor veri turu (27 Aralık 2026): 200.325 kayıtlı veritabanı, SQLite'tan ham satırlarla numpy dakika ızgarasında bağımsız hesap; denetçi 120.000 kayıtla kapalı biçimde doğruladı.
**Düzeltme:** ariza-defteri #77: kayitlar() limit verilmeyince sınırsız; özetler bütün kayıttan. Kesilen listelere (ekipman kartı, pano Pareto'su) toplam alanı eklendi.
**Kural:** K2: özet (sayı, toplam, Pareto) kesilmiş listeden hesaplanmaz; depo katmanında varsayılan sessiz LIMIT olmaz, sınırı isteyen açıkça verir ve toplamı söyler.
**Koruma:** ariza-defteri `tests/zor-veri.test.js` (CI: test.yml, `npm test`): sınır + 1 = 100.001 kayıtla özet, Pareto, kayıp dağılımı ve pano gerçek sayıyı verir. ortak: yok: her projenin depo katmanı ayrı; tara.py için "özet sorgusunda LIMIT" kuralı önerildi, yazılmadı.
**Türdeş:** Depoda `LIMIT|slice(0|AZAMI` arandı: tek kaynak store.js:167 idi (özet, ozet.csv, pano, bulgular, kim çözüyor, ekipman kartı, /v1/uretim duruşu). /v1/arizalar, pano kayıt listesi ve MCP zaten toplam söylüyor. nabiz, zimmet, destek-merkezi denetçinin D3 listesinde; bu işte dokunulmadı.
**Anahtar:** sessiz sınır, LIMIT, 100000, özet, Pareto, kesilmiş liste, K2
