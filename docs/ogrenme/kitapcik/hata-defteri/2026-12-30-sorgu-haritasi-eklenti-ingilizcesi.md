<!-- bolum: Arayüz -->
### VS Code eklentisinin komutları, ayarları ve yazdığı yorum yalnız Türkçeydi
**Etiket:** proje=sorgu-haritasi · tarih=2026-12-30 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** sorgu-haritasi, `vscode/package.json`, `vscode/src/adapter.mjs`
**Ne oldu:** Bulgular İngilizceydi ama komut adları, ayar adları (`semaDosyasi`) ve dosyaya eklenen `-- sorgu-haritasi: yoksay` yorumu Türkçe kalıyordu. Mağazadan kuran yabancı kullanıcı bunları anlamazdı.
**Kök neden:** İngilizce denetimi kodun ürettiği metne bakıyordu; paket bildirimindeki metinler ve kullanıcının dosyasına yazılan metin kapsam dışındaydı.
**Nasıl yakalandı:** Mağaza hazırlığında eklenti gerçek VS Code motorunda açılmadan önce bildirim dosyası okunurken.
**Düzeltme:** sorgu-haritasi #90: `package.nls.json` ve `package.nls.tr.json`, İngilizce ayar adları, `-- query-map: ignore` yorumu.
**Kural:** İki dilli üründe paket bildirimi (komut, ayar, açıklama) ve kullanıcının dosyasına yazılan metin de iki dilde olur.
**Koruma:** sorgu-haritasi `tests/vscode.test.mjs`, son iki test (CI: `npm test`, mcp klasörü). ortak: yok: portföyde tek VS Code eklentisi bu.
**Türdeş:** Yok; başka eklenti bulunmuyor.
**Anahtar:** VS Code, package.nls, İngilizce, yoksay yorumu, mağaza
