# MCP turu (ön test 4c): Kesit Python

Tarih: 19 Aralık 2026 · Ajan: D · Dallar: `main` ve `kaynak` (origin/kaynak) tarandı.

## Sonuç: MCP sunucusu yok, tur uygulanamadı
- `main` ve `kaynak` dallarının bütün dosyalarında (`git ls-tree -r`) MCP sunucusu yok: `McpServer`, `registerTool`, `@modelcontextprotocol` geçen dosya yok, `mcp/` klasörü yok, `package.json`'da MCP bağımlılığı yok. 49 PR'ın hiçbiri MCP sunucusu eklemiyor.
- "MCP" yalnız ders içeriği olarak geçiyor: `ders/mcp-protokolu/`, `kaynak/v2/p3/mcp-protokolu.js`, `kaynak/v2/n5/llm-ajanlar.js`, `uretec/p3/mcp_ders.py`.
- Otomatik denetim, görev turu ve `tests/mcp/gorevler.json` yapılmadı; PR açılmadı.

## Bulgu (ana oturum için)
- ysfdurak.com `araclar/portfoy/envanter.json` › `kesit-python.surumler` · envanterde "MCP" sürümü yazıyor · depoda MCP sunucusu olmalı ya da envanterde yazmamalı · depoda MCP sunucusu yok (MCP yalnız bir ders konusu) · O · doğrulanmış (`git ls-tree -r origin/main origin/kaynak | grep -i mcp`)
  Öneri: envanterden "MCP" kaldırılsın ya da Kesit Excel'deki gibi (formül motoru → alıştırma getir/denetle) bir MCP sunucusu yol haritasına eklensin. Kesit Excel'deki örnekte olduğu gibi `alistirma_getir`, `alistirma_denetle` ve Pyodide yerine yerel Python ile `kod_calistir` ikili yapıya uygun olurdu; karar kullanıcının.

**Sayılar:** K 0 · Y 0 · O 1 · D 0 · Puan: yok (MCP yok)
