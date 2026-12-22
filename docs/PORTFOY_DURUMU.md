# Portföy durum tablosu

Üretilen dosya: `python3 araclar/portfoy/matris.py --projeler projeler.json`. Kaynak: `araclar/portfoy/envanter.json`. Aylık portföy turu yeniden üretir; elle düzenleme, envanteri düzelt.

| Proje | Tür | Sürümler | İngilizce | Kurum kiti | Yük testi | Gece: tek + komşu | Kullanıcı gibi ajan | Tanıtım videosu |
|---|---|---|---|---|---|---|---|---|
| ysfdurak.com | statik, vps | tarayıcı | ✓ var | — gerekmez | 1000 kişi (ortak) | ✓ her gece | ✓ her gece (statik ajan) | — sitede kartı yok |
| ysfdurak.github.io | statik | tarayıcı | — gerekmez | — gerekmez | istemci performansı (her gün) | — (sunucusuz) | ✓ her gece (statik ajan) | — sitede kartı yok |
| aday_atolyesi | worker | tarayıcı, telefon (PWA) | ◐ kısmi | ✓ hazır | k6, depoda (her gece) | her gece, yalnız tek | ✓ proje senaryosu | TR+EN |
| ivme-oneri-kaizen | worker | tarayıcı, telefon (PWA), MCP | ✓ var | ✓ hazır | 1000 kişi (ortak) | ✓ her gece | ✓ proje senaryosu, yük altında her gece | TR+EN |
| pusula-is-takip | vps | tarayıcı, MCP | ✓ var | ✓ hazır | 1000 kişi (ortak) | ✓ her gece | ✓ proje senaryosu, yük altında her gece | TR+EN |
| destek-merkezi | vps, masaustu | tarayıcı, masaüstü (Access istemcisi) | ✓ var | ✓ hazır | 1000 kişi (ortak) | ✓ her gece | ✓ proje senaryosu, yük altında her gece | TR+EN |
| diyalog-atolyesi | vps | tarayıcı, MCP | ✓ var | ✓ hazır | 1000 kişi (ortak) | ✓ her gece | ✓ proje senaryosu, yük altında her gece | TR+EN |
| termin-olasiligi | vps | tarayıcı, MCP | ✓ var | ✓ hazır | 1000 kişi (ortak) | ✓ her gece | ✓ proje senaryosu, yük altında her gece | TR+EN |
| nabiz | vps | tarayıcı (telefon öncelikli), MCP | ✓ var | ✓ hazır | 1000 kişi (ortak) | ✓ her gece · kurum kipi de | ✓ proje senaryosu, yük altında her gece | ◷ kart 2026-12-17 sonrası |
| zimmet | vps | tarayıcı, MCP | ✓ var | ✓ hazır | 1000 kişi (ortak) | ✓ her gece · kurum kipi de | ✓ proje senaryosu, yük altında her gece | ◷ kart 2026-12-17 sonrası |
| kalkan | vps | tarayıcı, MCP | — gerekmez | ✓ hazır | 1000 kişi (ortak) | ✓ her gece · kurum kipi de | ✓ proje senaryosu, yük altında her gece | ◷ kart 2026-12-17 sonrası |
| emanet | vps | tarayıcı, MCP | ✓ var | ✓ hazır | 1000 kişi (ortak) | ✓ her gece · kurum kipi de | ✓ proje senaryosu, yük altında her gece | TR+EN |
| ariza-defteri | vps | tarayıcı, MCP | ✓ var | ✓ hazır | 1000 kişi (ortak) | ✓ her gece | ✓ proje senaryosu, yük altında her gece | ◷ kart 2026-12-17 sonrası |
| nabiz-analiz | vps | Python servisi, MCP | ✓ var | ✓ hazır | yalnız komşu olarak açılır (kendi senaryosu yok) | ✓ komşu olarak her gece | — arayüz yok (API) | ◷ kart 2026-12-17 sonrası |
| kiyas | statik | tarayıcı, MCP | ✓ var | ✓ hazır | istemci performansı (her gün) | — (sunucusuz) | ✓ her gece (statik ajan) | TR+EN |
| sorgu-haritasi | statik | tarayıcı, MCP | ✓ var | ✓ hazır | istemci performansı (her gün) | — (sunucusuz) | ✓ her gece (statik ajan) | TR+EN |
| sentetik-veri-atolyesi | statik | tarayıcı, MCP | ✓ var | ✓ hazır | istemci performansı (her gün) | — (sunucusuz) | ✓ her gece (statik ajan) | TR+EN |
| tesvik-laboratuvari | statik | tarayıcı, MCP | ✓ var | ✓ hazır | istemci performansı (her gün) | — (sunucusuz) | ✓ her gece (statik ajan) | TR+EN |
| measure-sieve | statik | tarayıcı, MCP | ✓ var | ✓ hazır | istemci performansı (her gün) | — (sunucusuz) | ✓ her gece (statik ajan) | TR+EN |
| sirdas | statik | tarayıcı, telefon (PWA), MCP, Excel eklentisi | ✓ var | ✓ hazır | istemci performansı (her gün) | — (sunucusuz) | ✓ her gece (statik ajan) | TR+EN |
| durus-ergonomi | statik, masaustu | tarayıcı, telefon (PWA), Windows | ✓ var | ✓ hazır | istemci performansı (her gün) | — (sunucusuz) | ✓ her gece (statik ajan) | TR+EN |
| video-zaman-etudu | statik, masaustu | tarayıcı, Windows | ✓ var | ✓ hazır | istemci performansı (her gün) | — (sunucusuz) | ✓ her gece (statik ajan) | TR+EN |
| butce-sapmasi-rapor-otomasyonu | statik, masaustu | tarayıcı (demo), Windows (Python + Excel makrosu) | ✓ var | ✓ hazır | istemci performansı (her gün) | — (sunucusuz) | ✓ her gece (statik ajan) | TR+EN |
| kivilcim-zihin-oyunlari | statik | tarayıcı, telefon (PWA) | — gerekmez | ✓ hazır | istemci performansı (her gün) | — (sunucusuz) | ✓ her gece (statik ajan) | — sitede kartı yok |
| kesit-sql | statik | tarayıcı, telefon (PWA) | — gerekmez | ✓ hazır | istemci performansı (her gün) | — (sunucusuz) | ✓ her gece (statik ajan) | TR+EN |
| kesit-python | statik | tarayıcı, telefon (PWA), MCP | — gerekmez | ✓ hazır | istemci performansı (her gün) | — (sunucusuz) | ✓ her gece (statik ajan) | TR+EN |
| kesit-powerbi | statik | tarayıcı, telefon (PWA) | — gerekmez | ✓ hazır | istemci performansı (her gün) | — (sunucusuz) | ✓ her gece (statik ajan) | TR+EN |
| kesit-istatistik | statik | tarayıcı, telefon (PWA) | — gerekmez | ✓ hazır | istemci performansı (her gün) | — (sunucusuz) | ✓ her gece (statik ajan) | TR+EN |
| kesit-excel | statik | tarayıcı, telefon (PWA), MCP | — gerekmez | ✓ hazır | istemci performansı (her gün) | — (sunucusuz) | ✓ her gece (statik ajan) | TR+EN |
| ingilizce-ogrenme-atolyesi | statik | tarayıcı | — gerekmez | ✓ hazır | istemci performansı (her gün) | — (sunucusuz) | ✓ proje senaryosu | TR+EN |
| ShiftFlow | statik, masaustu | Windows, tarayıcı (demo) | ✓ var | ✓ hazır | istemci performansı (her gün) | — (sunucusuz) | ✓ her gece (statik ajan) | TR+EN |
| unite-atolyesi | gizli | claude.ai yapıtı | — gerekmez | — gerekmez | — | — | — | — sitede kartı yok |
| warehouse-decision-lab | statik | tarayıcı (çevrimdışı tek dosya), MCP (salt okunur) | ✓ var | ✓ hazır | istemci performansı (her gün) | — (sunucusuz) | ✓ proje senaryosu | — sitede kartı yok |
| istatistik | gizli | gece arşivi (uygulama yok) | — gerekmez | — gerekmez | — | — | — | — sitede kartı yok |
| ysfdurak | belge | GitHub profil sayfası | — gerekmez | — gerekmez | — | — | — | — sitede kartı yok |

## Notlar

- **aday_atolyesi** İngilizce: Yalnız İngilizce tanıtım turu var; içerik Türk iş görüşmesine göre (karar: Türkçe kalır)
