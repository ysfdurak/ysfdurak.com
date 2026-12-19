# Emanet + Usta · MCP turu (19 Aralık 2026)

Yöntem: canlı bağlayıcıyla görev turu (salt okuma); otomatik denetim yerelde stdio.

## Otomatik denetim (yerel)
Araç 28 (okuyan 20) · Talimat var · K 0 · Y 0 · O 48 · D 29. O'ların hepsi açıklamasız parametre (FastMCP fonksiyon imzasında açıklama yok; seçenekler yalnız araç açıklamasında). D: `dil` parametresi yok. `cihaz_gecmisi` yanlış türde parametreyle hata dönmedi (O).

## Görev turu: 8/10
| Görev | Araç | Sonuç |
|---|---|---|
| Kırmızı konular | risk_haritasi | sadece="kirmizi" doğru (4); sadece="kırmızı" YANLIŞ: 28 konunun hepsi |
| Tek kişiye kalanlar (14 gün) | tek_kisiye_kalanlar | Doğru (Sorter arızası tek kişi) |
| Olmayan kişi giderse | ya_giderse | İyi hata: kişi listesini veriyor |
| Wi-Fi nasıl çözüldü | nasil_cozuldu | Doğru; metinler kullanici_metni alanında (enjeksiyon ayrımı var) |
| Açık çağrılar | cagrilari_listele | Doğru; durum="açık" de çalıştı |
| Bilinmeyen birim | cagrilari_listele | Sessiz boş liste (kodda doğrulandı) |
| Yazma/onay/yetki | — | Canlıda denenmedi; yazan araçlar talimatta onaylı, rol sınırı test_cok_goz.py'de |

## Bulgular
- risk_haritasi · sadece:"kırmızı" · yalnız kırmızı · bütün konular · Y · doğrulanmış → PR #63
- cagrilari_listele · birim:bilinmeyen · hata · sessiz boş · Y · doğrulanmış (kod) → PR #63
- 48 parametre açıklamasız · O · ayrı iş
- dil parametresi yok · D

PR: https://github.com/ysfdurak/emanet/pull/63 (MCP'ye dokunan 148/148 test)
