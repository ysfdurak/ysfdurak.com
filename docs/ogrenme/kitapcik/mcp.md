# MCP el kitabı

MCP (Model Context Protocol), bir yapay zekâ istemcisinin (Claude gibi) senin uygulamanın araçlarını çağırabilmesi için ortak dil. Projelerinde ikili yapı kuralı var: aynı çekirdek hem web arayüzüne hem MCP'ye hizmet eder, kural kopyalanmaz. Kaynaklar: ivme `docs/MCP_REHBERI.md`, emanet `emanet/api.py` ve `emanet/mcp_sunucu.py`, measure-sieve `mcp/server.mjs`.

## Temeller

### MCP nedir: araçlar ve JSON-RPC
**Nerede:** İstemci ile sunucu arasındaki mesajlar
**Ne işe yarar:** Sunucu araçlarını tanıtır (ad, açıklama, giriş şeması), istemci gerektiğinde çağırır. Mesajlar JSON-RPC: `initialize` tanışma, `tools/list` araç listesi, `tools/call` çağrı, `ping` yoklama.
**Senin projelerinde:** İvme'de istek `app/api/mcp/route.ts`'e gelir, `lib/mcp-protocol.ts` mesajı çözer, `lib/mcp-tools.ts` aracı çalıştırır.
**Akış:** İstemci (Claude) bağlanır: initialize → tools/list: araçlar, açıklamalar, giriş şemaları → kullanıcı soru sorar → model aracı seçer: tools/call → sunucu çekirdeği çağırır, sonucu döner → model sonuca göre cevaplar
**Anahtar:** araç, JSON-RPC, tools/list, tools/call

### İki taşıma: stdio ve Streamable HTTP
**Nerede:** Sunucunun nasıl başlatıldığı
**Ne işe yarar:** stdio: istemci sunucuyu kendi bilgisayarında program olarak başlatır, mesajlar giriş-çıkış üzerinden gider; yerel dosyalara erişen araçlar için. Streamable HTTP: sunucu bir web adresidir (`/api/mcp`), istemci HTTP ile bağlanır; sunucudaki veriye erişen araçlar için.
**Senin projelerinde:** Measure Sieve stdio: `node server.mjs <izinli klasör>`. İvme ve Emanet Streamable HTTP: İvme `/api/mcp`, Emanet `/mcp` (`stateless_http=True`: her istek bağımsız, sunucu oturum tutmaz).
**Senaryo:** Bir mülakatçı "Measure Sieve'in MCP'sini neden sunucuya koymadın?" diye soruyor. Cevabın? → Araçlar kullanıcının bilgisayarındaki PBIX/PBIP dosyalarını ve açık Power BI Desktop'ı okuyor. Dosya sunucuya gitmesin diye sunucu yerelde stdio ile çalışıyor; yalnız izinli klasörleri görüyor.
**Karşılaştırma:** stdio: istemci sunucuyu kendi bilgisayarında başlatır; yerel dosyalar; ağ yok (Measure Sieve)
Streamable HTTP: sunucu bir web adresi; anahtarla bağlanılır; sunucudaki veri (İvme, Emanet, Pusula)
**Anahtar:** stdio, Streamable HTTP, stateless, yerel dosya

### Salt okuma ve araç işaretleri
**Nerede:** Araç tanımındaki `annotations`
**Ne işe yarar:** `readOnlyHint: true` aracın hiçbir şeyi değiştirmediğini, `destructiveHint` silip silmediğini, `openWorldHint` dış dünyaya çıkıp çıkmadığını istemciye söyler. İstemci yazan araçlar için kullanıcıdan onay isteyebilir.
**Senin projelerinde:** Measure Sieve araçlarının çoğu `readOnlyHint: true`; devir belgesini diske yazan araç `readOnlyHint: false, destructiveHint: false` ve var olan dosyanın üzerine yazmıyor. İvme'nin 5 aracı salt okuma: kabul, ret gibi kararlar web'de kalıyor.
**Anahtar:** readOnlyHint, destructiveHint, kararlar web'de

## Senin MCP sunucuların

### İvme: tek paket, varsayılan kapalı
**Nerede:** Tanımlar → Yapay zekâ erişimi (MCP); `.env` → `IVME_EDITION=surec`
**Ne işe yarar:** MCP kodu her kurulumda var ama sistem yöneticisi açana kadar kapalı (uç 404 döner). Kurum hiç açılmasın isterse BT kilidi `IVME_EDITION=surec` verir.
**Senin projelerinde:** 1.0.2'ye kadar iki ayrı paket (süreç ve yapay zekâ) vardı; Aralık 2026'da tek pakete geçildi. Araçlar: `bekleyen_islerim`, `oneri_detayi`, `benzer_oneriler`, `gecikenler`, `kazanc_ozeti`.
**Akış:** Kurulum: MCP kodu var ama kapalı (uç 404) → yönetici Tanımlar'dan açar → kişi kendi anahtarını üretir (bir kez gösterilir, 90 gün) → istemci anahtarla bağlanır → yalnız kişinin web'de görebildiğini görür → BT kilidi IVME_EDITION=surec ise hiç açılamaz
**Anahtar:** tek paket, varsayılan kapalı, IVME_EDITION=surec, 404

### Görünürlük kuralı tek yerde
**Nerede:** İvme `lib/model.ts` → `canSee`, `redactProposal`
**Ne işe yarar:** Model, anahtar sahibinin web'de görebildiğinden fazlasını göremez; anonim önerenin adı MCP'de de gizli. Araçlar çekirdeğin aynı işlevlerini çağırır.
**Senin projelerinde:** Yetki kuralı değişirse web ve MCP birlikte değişir; MCP için kural kopyalanmadı. Model ekleri (fotoğraf, PDF) görmez.
**Anahtar:** canSee, redactProposal, kopyalanmadı, ekler yok

### Anahtar yönetimi
**Nerede:** İvme: menü → Bildirim tercihim → Anahtar oluştur
**Ne işe yarar:** Kişi kendi anahtarını üretir; bir kez gösterilir, 90 gün geçerli, kişi başına en fazla 3. Veritabanında SHA-256 özeti tutulur. Kişi pasife alınırsa, anahtar iptal edilirse ya da MCP kapatılırsa anahtar çalışmaz.
**Senin projelerinde:** Emanet'te anahtar özetleri ortam değişkeninden okunur ve `hmac.compare_digest` ile karşılaştırılır.
**Anahtar:** bir kez gösterilir, 90 gün, en fazla 3, özet

### Emanet ve Usta araçları
**Nerede:** Claude'da bağlayıcı olarak ekli Emanet sunucusu
**Ne işe yarar:** Risk haritası, ya giderse analizi, tek kişiye kalan konular, çağrı açma ve listeleme, devir ve eğitim planı gibi işler sohbetten yapılır.
**Senin projelerinde:** Emanet'in MCP'si web sunucusuyla aynı süreçte `/mcp` adresinde; veriler sentetik ve her gece sıfırlanıyor. Bu sohbette de Emanet ve Pusula sunucuları bağlı.
**Anahtar:** risk_haritasi, cagri_ac, /mcp, aynı süreç

### Measure Sieve: izinli klasör ve Desktop köprüsü
**Nerede:** `mcp/server.mjs`, `mcp/files.mjs`, `mcp/desktop.mjs`
**Ne işe yarar:** Sunucu yalnız başlatırken verilen klasörlerin içini okur; dışarıdaki yolu reddeder. Açık Power BI Desktop'a PowerShell köprüsüyle bağlanıp sayıları ölçer.
**Senin projelerinde:** Dokuz araç: `modeli_tara`, `oge_detayi`, `soyagaci`, `devir_belgesi`, `silme_plani`, `temiz_kopya_olustur`, `desktop_listele`, `degerleri_olc`, `degerleri_karsilastir`.
**Anahtar:** izinli klasör, dokuz araç, Desktop köprüsü
