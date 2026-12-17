# Sorgu Haritası · yeniden denetim (taze denetçi, 17 Aralık 2026)

Sürüm: `claude/tarama-19` @ b47cfff, kendi kopyam `Y/klon`; "eski" = `D/eski` (0.7.x). Denetim sürerken ana depoya `ba980fb` (yalnız hoyrat testi) eklendi; denetlenen kod bu değil b47cfff.
Yöntem: düzeltmeleri okudum, sonra kendi yazdığım sorguları çekirdek üzerinden koşturdum; sonuçlar SQLite 3.53 ve geçici yerel PostgreSQL 16'da gerçekten çalıştırılarak karşılaştırıldı. Öne çıkanlar (N1, N3, N4, N5) Chromium'da ekrandan da doğrulandı; konsol hatası yok.
Kapı: 8444'te başka bir denetimin sunucusu (Aday Atölyesi) vardı; dokunulmadı, 8471 kullanıldı.

## Ciddiyet 3 maddeler

| Madde | Durum | Kanıt |
|---|---|---|
| P1 sürüm farkı | **Kısmen** | 51 yeni değişiklik (DISTINCT, LIMIT/OFFSET, sabit, işleç, NULL işleme, HAVING, küme işleci, pencere çerçevesi, CAST, tamsayı/ondalık bölme): 0 tanesine "fark yok" dendi; 41'i SQLite'ta sonucu gerçekten değiştiriyordu. Ama dbt/Jinja içindeki fark kaçıyor: N4 |
| P2 öneri sonucu değiştiriyor | **Düzelmiş** | 39 sorgu × 8 lehçe × şemalı/şemasız, 25 rastgele tablo (NULL ve 0 dahil), 15.300 karşılaştırma, 904 uygulama: SQLite'ta 0 sonuç farkı |
| P3 öneri sorguyu bozuyor, puan 100 | **Kısmen** | Raporlanan GROUP BY hâli düzgün. Aynı hata `ORDER BY 1` önerisi bölme önerisiyle birlikte uygulanınca sürüyor: N3 (PostgreSQL hata veriyor, ekran 100/100) |
| P5 çift sayım | **Kısmen** | Şemalı 989 rastgele join ağacı: yanlış alarm 0, kaçan 0 (eskide 440 kaçan). Şemasız çoğul/İngilizce adlarda ve USING'de kaçıyor: N5, N6 |
| P6 LEFT → INNER | **Kısmen, gerileme var** | Rastgele WHERE / sonraki join / dış sorgu koşulları (4.296 farklı sorgu): yanlış alarm 0 (eski 51), kaçan 405 (eski 2.241). Bu üreteçte parametre ve tek argümanlı ISNULL yoktu; onlarda yeni yanlış alarm: N1, N2 |
| P7 FULL JOIN | **Düzelmiş** | 298 koşul, 40 rastgele tablo: söylenen LEFT/RIGHT/INNER etkisi hiç yanlış çıkmadı; 8 koşulda susuyor (iki tarafı karıştıran COALESCE) |
| P8 APPLY / LATERAL VALUES | **Düzelmiş** | CROSS/OUTER APPLY, hesaplı VALUES, `x.*`, CTE üzerinden, SELECT içi alt sorgu: hepsi doğru kaynakta |

**Temiz sorgular:** 45 gerçekçi sorgu, şemalı ve şemasız. Yeni yanlış alarm yalnız N1 (isteğe bağlı parametre). `WHERE ROWNUM = 1` için yeni "ORDER BY yok" uyarısı da çıkıyor; doğru ama varlık denetiminde gürültü olabilir.
**Hız:** 2.000 satırda CTE zinciri, 2.000 sütun, UNION, 500 ifade: 53–108 ms (eski 50–135). Ekranda 0,6 sn. Tek yavaşlama N10.
**Var olan testler:** 120 testte 118 geçti, 1 atlandı, 1 düştü (`mcp.test.mjs`: kopyada npm paketi kurulu değil, kodla ilgisi yok).

## Yeni bulgular

### N1 · İsteğe bağlı parametre kalıbına "LEFT JOIN fiilen INNER JOIN" deniyor · Ciddiyet 3 · YENİ (gerileme)
Adım: T-SQL `SELECT s.id, k.durum FROM siparis s LEFT JOIN kargo k ON k.id = s.kargo_id WHERE @d IS NULL OR k.durum = @d`.
Görülen: [Yüksek], puan 80 (eski 100); öneri "Eşleşmeyenler istenmiyorsa INNER JOIN yaz". `$1`, `:d`, `?` ile bütün denenen lehçelerde aynı. `CASE WHEN @d IS NULL …`, `@d IS NULL AND k.durum IS NULL` ve `k.durum IS NOT DISTINCT FROM $1` de yanlış.
Beklenen: bulgu yok. [SQLite] parametre NULL iken LEFT 2, INNER 1 satır. Rapor yordamlarının en yaygın süzgeç kalıbı.
Neden: `nulls.js` `case 'param'` → `nul: false`; parametre NULL olamaz sayılıyor. `nul: true` olmalı.

### N2 · MySQL ve Databricks'te `ISNULL(k.id)` ters okunuyor · Ciddiyet 2 · YENİ (gerileme)
Adım: MySQL `… LEFT JOIN kargo k … WHERE ISNULL(k.id)` (ya da `= 1`); Databricks `isnull(k.id)`.
Görülen: "LEFT JOIN fiilen INNER JOIN". Beklenen: susmalı; koşul tam tersine yalnız eşleşmeyenleri getirir, INNER yazılırsa sonuç boşalır.
Neden: tek argümanlı ISNULL "NULL girerse NULL çıkar" işlevlerine düşüyor. `TO_JSON_STRING` (BigQuery) de öyle, o eskiden beri.

### N3 · "Güvenli öneriler" birlikte uygulanınca çalışan sorgu bozuluyor, ekran 100/100 · Ciddiyet 3 · Eskiden beri (P3'ün kapanmayan hâli)
Adım: `SELECT DISTINCT a.x / a.y FROM a ORDER BY 1` › Riskler › "Güvenli önerileri SQL'e uygula (2)".
Görülen: `SELECT DISTINCT a.x / NULLIF(a.y, 0) FROM a ORDER BY a.x / a.y`, "100/100 Risk bulunmadı". [PostgreSQL 16] "for SELECT DISTINCT, ORDER BY expressions must appear in select list".
Aynısı: `SELECT a.x / a.y, COUNT(*) AS n … GROUP BY 1 ORDER BY 1` ("column a.x must appear in the GROUP BY clause"), `GROUP BY ROLLUP (1)`, `DISTINCT ON (a.x / a.y) a.x / a.y AS o … ORDER BY 1`.
Beklenen: sütunun takma adı yoksa ve öteki öneri aynı ifadeyi değiştiriyorsa `ORDER BY 1` bırakılmalı. Neden: `fixKept` ORDER BY'daki `1`'i işaret ettiği ifadeye çevirmiyor; `orderByName` eski metni yazıyor. Testler SQLite'ta koştuğu için görülmedi (SQLite bu sorguyu kabul eder).

### N4 · dbt/Jinja içindeki değişiklikte "anlam farkı yok" · Ciddiyet 3 · Eskiden beri (P1'in kapanmayan hâli)
Adım: eski `SELECT a.x FROM {{ ref('m') }} a WHERE a.g > {{ var('gun', 7) }}`, yeni `var('gun', 30)`.
Görülen: "İki sürüm arasında anlam farkı yok. Yalnız boşluk, yorum, takma ad …". `{% if is_incremental() %}` → `{% if target.name == 'dev' %}` ve `config(materialized='table')` → `'incremental'` de aynı. `ref` ve makro argümanı değişikliği yakalanıyor.
Beklenen: en azından "sınıflanamayan fark". Neden: kanıt, Jinja SQL'e çevrildikten sonraki metinde aranıyor; özgün metnin `{{ }}` / `{% %}` parçaları da karşılaştırılmalı.

### N5 · Çoğul ve İngilizce tablo adlarında P5 aynen sürüyor, puan 100 · Ciddiyet 3 · Eskiden beri
Adım: şemasız `SELECT c.id, SUM(o.total) r, SUM(p.amount) p FROM customers c LEFT JOIN orders o ON o.customer_id=c.id LEFT JOIN payments p ON p.customer_id=c.id GROUP BY c.id`.
Görülen: "100/100 Risk bulunmadı". [SQLite] 150 ve 60 yerine 450 ve 120. `orders` + `order_items`, `siparisler` + `siparis_kalemleri`, `Orders` + `[Order Details]` (iki tarafta OrderID) da 100 (iki tarafın da SUM'ı varken; yalnız üst tablo toplanınca 93, o da "kullanılmayan join" yüzünden). Tekil `musteri/siparis` ile 86, şema yapıştırılınca 60.
Beklenen: ad kalıbı çoğul eki (-s, -es, -ies, -ler, -lar) soyularak bakılmalı. Arayüzün İngilizce örnekleri için asıl durum bu.

### N6 · `USING (…)` ile yazılan join'de çift sayım hiç aranmıyor · Ciddiyet 2 · Eskiden beri
Adım: PostgreSQL, anahtarlı şemayla `SELECT SUM(s.total), SUM(o.amount) FROM orders s JOIN payments o USING (customer_id)`.
Görülen: 100/100. `ON` ile yazılınca bulunuyor. Neden: eşitlikler yalnız `j.on`'dan toplanıyor.

### N7 · Çoğalan satır bir adım sonra toplanınca ya da sayılınca görülmüyor · Ciddiyet 2 · Eskiden beri
Adım (anahtarlı şemayla): `WITH x AS (SELECT s.musteri_id, s.tutar, d.adet FROM siparis s JOIN siparis_detay d ON d.siparis_id = s.id) SELECT x.musteri_id, SUM(x.tutar) FROM x GROUP BY x.musteri_id`; iki bire-çok join'de `COUNT(s.id), COUNT(o.id)`; `SUM(s.tutar) … CROSS JOIN urun`.
Görülen: üçü de 100/100. Beklenen: uyarı ya da belgede "bu hâl denetlenmez" notu.

### N8 · LEFT → INNER: kaçan yazımlar · Ciddiyet 2 · Eskiden beri
`WHERE EXISTS (SELECT 1 FROM bolge b WHERE b.id = k.bolge_id)`, `HAVING MAX(k.agirlik) > 5`, iki yerde okunan CTE'nin her kullanımda süzülmesi: 100/100. Daha seyrek: `NOT (k.n IN (SELECT …))`, `(k.n = 1) IS TRUE` anlamına gelen çift olumsuz.

### N9 · "Koşulu ON'a taşı" metni OR'lu koşulda parantezi düşürüyor · Ciddiyet 2 · Eskiden beri
Adım: `… LEFT JOIN k ON k.id=s.kid WHERE k.d='X' OR k.t=2`.
Görülen: "ON <eşleşme> AND k.d='X' OR k.t=2". Yapıştıran kişi eşleşmeye bakmadan `k.t=2` olan bütün satırları bağlar.
Beklenen: `AND (k.d='X' OR k.t=2)`.

### N10 · Çok join ve çok koşulda yavaşlama · Ciddiyet 1 · YENİ
200 zincir join + 1.600 koşul (2.000 satır): 1.381 ms (eski 541), karşılaştırmayla 3,5 sn (eski 1,5). 60 join + 1.500 koşulda 0,3 sn; gerçek sorguda hissedilmez.

### N11 · Karşılaştırmanın uç durumları · Ciddiyet 1 · Eskiden beri
"Fark yok" denenler: yalnız ı/i ile ayrılan ad (`tutari` / `tutarı`; `fold.js`'te bilerek seçilmiş), MySQL `/*!80000 , a.y */` (çalışan yorum), BigQuery'de tablo adının harfi (`Orders` / `orders`), T-SQL `FOR JSON AUTO`'da takma ad ve `FOR JSON PATH`'te sütun adının harfi (çıkan JSON anahtarı değişir).

### N12 · Databricks `LATERAL VIEW stack(…) t AS k, v` kökeni uydurma · Ciddiyet 1 · Eskiden beri
`k ← satis.k`, `v ← satis.v` gösteriliyor; doğrusu satis.oca, satis.sub.

## Öneri: birleştirmeden önce
N1, N2 (bu dalın getirdiği gerilemeler) ve N3 kapatılmalı; N4 ile N5 aynı turda yapılırsa P1 ve P5 gerçekten kapanır. Koruma: N3 için testin PostgreSQL'de de koşması (SQLite bu hatayı kabul ediyor); N1 için koşul listesine parametreli satırlar.

## Denenemeyenler
Gerçek SQL Server, Oracle, MySQL, BigQuery, Databricks yok: N2 ve N11'in lehçe davranışı belge bilgisine dayanır. MCP, VS Code eklentisi, telefon denenmedi. P4 ve P9–P30 ayrıca sınanmadı.

Betikler: `Y/t/` (fark, oneri, null, full, fan, temiz, p, pg, param, ui).
