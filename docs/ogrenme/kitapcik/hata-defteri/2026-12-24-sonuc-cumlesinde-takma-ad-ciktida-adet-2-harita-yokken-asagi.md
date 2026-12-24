<!-- bolum: Ürün ve iş mantığı -->
### Sonuç cümlesinde takma ad, çıktıda "Adet~2", harita yokken "aşağıdaki harita" şeridi
**Etiket:** proje=sorgu-haritasi · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** sorgu-haritasi, `web/js/analyze.js`, `web/js/parser.js`, `web/js/app.js`, `web/index.html` (24 Aralık 2026)
**Ne oldu:** `UPDATE s … FROM dbo.Satir s` için cümle "s tablosunu güncelliyor" diyordu; MERGE'de ikinci kez yazılan sütun "Adet~2" görünüyordu; okunamayan sorgudan sonra altta harita yokken "Aşağıdaki harita önceki sorguya ait" yazısı kalıyordu; şema kutusunun ekran okuyucu etiketi yoktu.
**Kök neden:** Çözümleyici takma adı tabloya bağlıyor ama yalnız haritadaki kutunun adını düzeltiyordu, cümlenin okuduğu alan ham adla kalıyordu. İç benzersizlik eki (~2) kullanıcıya sızıyordu. `renderPanel` harita yoksa erken dönüyor, şeridi güncelleyen satıra hiç varmıyordu.
**Nasıl yakalandı:** Çok gözlü denetimde ekran okunarak.
**Düzeltme:** Hedefin adı çözümlenince cümle alanı da güncellenir; MERGE satırı hangi işlemden geldiğini taşır; erken dönüşler şeridi günceller, haritalanan ifade yoksa şerit hiç çıkmaz; etiket eklendi. 0.8.5.
**Kural:** Erken `return` ile çıkan çizim fonksiyonu, sonda yapılan temizliği de yapmalı. İç ayırt edici ek kullanıcıya gösterilmez.
**Koruma:** `tests/kucuk-metin.test.mjs` (önce 3 kırmızı) ve `tests/ekran/ekran.json` "SQH-07" maddesi
**Türdeş:** DELETE, ifade listesi, belge ve MCP yanıtı aynı alanı okuyor, birlikte düzeldi. "(1. değer)" ve "(satır)" İngilizcede de Türkçe çıkıyordu, SQL sözcüğüne çevrildi. Sayfadaki bütün metin kutuları etiket için testle tarandı.
**Anahtar:** takma ad, alias, MERGE, erken return, eski sonuç şeridi, aria, etiket
