# Portföy durum tablosu

Üretilen dosya: `python3 araclar/portfoy/matris.py --projeler projeler.json`. Kaynak: `araclar/portfoy/envanter.json`. Aylık portföy turu yeniden üretir; elle düzenleme, envanteri düzelt.

| Proje | Tür | Sürümler | İngilizce | Kurum kiti | Yük testi | Gece: tek + komşu | Kullanıcı gibi ajan | Tanıtım videosu |
|---|---|---|---|---|---|---|---|---|
| ysfdurak.com | statik, vps | tarayıcı | ✓ var | — gerekmez | 1000 kişi (ortak) | ✓ her gece | ✓ her gece (statik ajan) | — sitede kartı yok |
| ysfdurak.github.io | statik | tarayıcı | — gerekmez | — gerekmez | istemci performansı (her gün) | — (sunucusuz) | ✓ her gece (statik ajan) | — sitede kartı yok |
| aday_atolyesi | worker | tarayıcı, telefon (PWA) | ◐ kısmi | ✗ yok | k6, depoda (haftalık) | haftalık, yalnız tek | ✓ proje senaryosu | TR+EN |
| ivme-oneri-kaizen | worker | tarayıcı, telefon (PWA), MCP | ✓ var | ✓ hazır | 1000 kişi (ortak) | ✓ her gece | ✓ proje senaryosu, yük altında her gece | TR+EN |
| pusula-is-takip | vps | tarayıcı, MCP | ✓ var | ◐ kısmi | 1000 kişi (ortak) | ✓ her gece | ✓ proje senaryosu, yük altında her gece | TR+EN |
| destek-merkezi | vps, masaustu | tarayıcı, masaüstü (Access istemcisi) | ✓ var | ✓ hazır | 1000 kişi (ortak) | ✓ her gece | ✓ proje senaryosu, yük altında her gece | TR+EN |
| diyalog-atolyesi | vps | tarayıcı, MCP | ✗ yok | ◐ kısmi | 1000 kişi (ortak) | ✓ her gece | ✓ proje senaryosu, yük altında her gece | TR+EN |
| termin-olasiligi | vps | tarayıcı, MCP | ✓ var | ◐ kısmi | 1000 kişi (ortak) | ✓ her gece | ✓ proje senaryosu, yük altında her gece | TR+EN |
| nabiz | vps | tarayıcı (telefon öncelikli), MCP | ✗ yok | ◐ kısmi | 1000 kişi (ortak) | ✓ her gece · kurum kipi de | ✓ proje senaryosu, yük altında her gece | — sitede kartı yok |
| zimmet | vps | tarayıcı, MCP | ✗ yok | ◐ kısmi | 1000 kişi (ortak) | ✓ her gece · kurum kipi de | ✓ proje senaryosu, yük altında her gece | — sitede kartı yok |
| kalkan | vps | tarayıcı, MCP | ✗ yok | ◐ kısmi | 1000 kişi (ortak) | ✓ her gece · kurum kipi de | ✓ proje senaryosu, yük altında her gece | — sitede kartı yok |
| emanet | vps | tarayıcı, MCP | ✗ yok | ◐ kısmi | 1000 kişi (ortak) | ✓ her gece · kurum kipi de | ✓ proje senaryosu, yük altında her gece | — sitede kartı yok |
| ariza-defteri | vps | tarayıcı, MCP | ✗ yok | ◐ kısmi | 1000 kişi (ortak) | ✓ her gece | ✓ proje senaryosu, yük altında her gece | — sitede kartı yok |
| nabiz-analiz | vps | Python servisi, MCP | ✗ yok | ◐ kısmi | yalnız komşu olarak açılır (kendi senaryosu yok) | ✓ komşu olarak her gece | — arayüz yok (API) | — sitede kartı yok |
| kiyas | statik | tarayıcı, MCP | ✓ var | ✗ yok | istemci performansı (her gün) | — (sunucusuz) | ✓ her gece (statik ajan) | TR+EN |
| sorgu-haritasi | statik | tarayıcı, MCP | ✓ var | ◐ kısmi | istemci performansı (her gün) | — (sunucusuz) | ✓ her gece (statik ajan) | TR+EN |
| sentetik-veri-atolyesi | statik | tarayıcı, MCP | ✓ var | ✗ yok | istemci performansı (her gün) | — (sunucusuz) | ✓ her gece (statik ajan) | TR+EN |
| tesvik-laboratuvari | statik | tarayıcı, MCP | ✓ var | ✗ yok | istemci performansı (her gün) | — (sunucusuz) | ✓ her gece (statik ajan) | TR+EN |
| measure-sieve | statik | tarayıcı, MCP | ✓ var | ✗ yok | istemci performansı (her gün) | — (sunucusuz) | ✓ her gece (statik ajan) | TR+EN |
| sirdas | statik | tarayıcı, telefon (PWA), MCP, Excel eklentisi (yapımda, PR #17) | ✓ var | ✗ yok | istemci performansı (her gün) | — (sunucusuz) | ✓ her gece (statik ajan) | TR+EN |
| durus-ergonomi | statik, masaustu | tarayıcı, telefon (PWA), Windows | ✓ var | ◐ kısmi | istemci performansı (her gün) | — (sunucusuz) | ✓ her gece (statik ajan) | TR+EN |
| video-zaman-etudu | statik, masaustu | tarayıcı, Windows | ✓ var | ◐ kısmi | istemci performansı (her gün) | — (sunucusuz) | ✓ her gece (statik ajan) | TR+EN |
| butce-sapmasi-rapor-otomasyonu | statik, masaustu | tarayıcı (demo), Windows (Python + Excel makrosu) | ✓ var | ✗ yok | istemci performansı (her gün) | — (sunucusuz) | ✓ her gece (statik ajan) | TR+EN |
| kivilcim-zihin-oyunlari | statik | tarayıcı, telefon (PWA) | ✗ yok | ✗ yok | istemci performansı (her gün) | — (sunucusuz) | ✓ her gece (statik ajan) | — sitede kartı yok |
| kesit-sql | statik | tarayıcı, telefon (PWA) | — gerekmez | ✗ yok | istemci performansı (her gün) | — (sunucusuz) | ✓ her gece (statik ajan) | TR+EN |
| kesit-python | statik | tarayıcı, telefon (PWA), MCP | — gerekmez | ✗ yok | istemci performansı (her gün) | — (sunucusuz) | ✓ her gece (statik ajan) | TR+EN |
| kesit-powerbi | statik | tarayıcı, telefon (PWA) | — gerekmez | ✗ yok | istemci performansı (her gün) | — (sunucusuz) | ✓ her gece (statik ajan) | TR+EN |
| kesit-istatistik | statik | tarayıcı, telefon (PWA) | — gerekmez | ✗ yok | istemci performansı (her gün) | — (sunucusuz) | ✓ her gece (statik ajan) | TR+EN |
| kesit-excel | statik | tarayıcı, telefon (PWA), MCP | — gerekmez | ✗ yok | istemci performansı (her gün) | — (sunucusuz) | ✓ her gece (statik ajan) | TR+EN |
| ingilizce-ogrenme-atolyesi | statik | tarayıcı | — gerekmez | ✗ yok | istemci performansı (her gün) | — (sunucusuz) | ✓ proje senaryosu | TR+EN |
| ShiftFlow | statik, masaustu | Windows, tarayıcı (demo) | ✓ var | ◐ kısmi | istemci performansı (her gün) | — (sunucusuz) | ✓ her gece (statik ajan) | TR+EN |
| unite-atolyesi | gizli | claude.ai yapıtı | — gerekmez | — gerekmez | — | — | — | — sitede kartı yok |

## Notlar

- **aday_atolyesi** İngilizce: Yalnız İngilizce tanıtım turu var; içerik Türk iş görüşmesine göre (karar: Türkçe kalır)
- **aday_atolyesi** kurum kiti: Worker: İvme gibi iki yol (kurumun Cloudflare hesabı ya da Docker'da workerd), KURULUM.md ve Release kiti gerekir
- **pusula-is-takip** kurum kiti: Docker ve pilot kurulum belgesi var; Release kurulum kiti ve kurum kipi belgesi yok
- **diyalog-atolyesi** İngilizce: Olsa iyi: soru sorma ve liderlik pratiği evrensel; yapay zekâ karakterleri ve geri bildirim dili çevrilmeli (orta efor)
- **diyalog-atolyesi** kurum kiti: Docker var; yapay zekâ anahtarı kurumdan, KURULUM.md ve Release kiti yok
- **termin-olasiligi** kurum kiti: Docker ve KURULUM.md var; Release kurulum kiti yok
- **nabiz** İngilizce: Olsa iyi: TPM evrensel; Arıza Defteri ve Nabız Analiz ile birlikte (pilottan sonra)
- **nabiz** kurum kiti: Docker ve kurum kipi var; KURULUM.md ve Release kiti yok
- **zimmet** İngilizce: Olsa iyi: zimmet takibi evrensel (pilottan sonra, düşük efor)
- **zimmet** kurum kiti: Docker ve kurum kipi var; KURULUM.md ve Release kiti yok
- **kalkan** İngilizce: Düşük öncelik: Fine-Kinney evrensel ama İSG mevzuat atıfları Türkiye'ye özgü
- **kalkan** kurum kiti: Docker ve kurum kipi var; KURULUM.md ve Release kiti yok
- **emanet** İngilizce: Olsa iyi: kişiye bağımlılık riski evrensel; Usta çağrı modeli Türkçe metinle eğitildi (orta efor)
- **emanet** kurum kiti: Docker, kurum kipi ve KURULUM.md var; Release kurulum kiti yok
- **ariza-defteri** İngilizce: Olsa iyi: Nabız ile birlikte
- **ariza-defteri** kurum kiti: Docker var; kurum kipi, KURULUM.md ve Release kiti yok
- **nabiz-analiz** İngilizce: Olsa iyi: rapor metinleri, Nabız ile birlikte
- **nabiz-analiz** kurum kiti: Docker var; KURULUM.md ve Release kiti yok
- **kiyas** kurum kiti: Statik: Release'e dist zip + "iç ağdaki web sunucusuna kopyalayın" rehberi gerekir
- **sorgu-haritasi** kurum kiti: Release ve KURULUM.md var; sitede "Kurumunuzda kurun" alanı yok
- **sentetik-veri-atolyesi** kurum kiti: Statik: Release'e dist zip + "iç ağdaki web sunucusuna kopyalayın" rehberi gerekir
- **tesvik-laboratuvari** kurum kiti: Statik: Release'e dist zip + "iç ağdaki web sunucusuna kopyalayın" rehberi gerekir
- **measure-sieve** kurum kiti: Statik: Release'e dist zip + "iç ağdaki web sunucusuna kopyalayın" rehberi gerekir
- **sirdas** kurum kiti: Statik: Release'e dist zip + "iç ağdaki web sunucusuna kopyalayın" rehberi gerekir
- **durus-ergonomi** kurum kiti: Kurulum ve taşınabilir exe var; kurum dağıtım notu ve KURULUM.md yok
- **video-zaman-etudu** kurum kiti: Windows zip var; kurum dağıtım notu ve KURULUM.md yok
- **butce-sapmasi-rapor-otomasyonu** kurum kiti: Masaüstü: Python paketi ve Excel makrolu kitap için Release, kurum dağıtım notu ve KURULUM.md gerekir
- **kivilcim-zihin-oyunlari** İngilizce: Olsa iyi: oyunların çoğu dilden bağımsız; kelime oyunları Türkçe kalır (düşük-orta efor)
- **kivilcim-zihin-oyunlari** kurum kiti: Statik: Release'e dist zip + "iç ağdaki web sunucusuna kopyalayın" rehberi gerekir
- **kesit-sql** kurum kiti: Statik: Release'e dist zip + "iç ağdaki web sunucusuna kopyalayın" rehberi gerekir
- **kesit-python** kurum kiti: Statik: Release'e dist zip + "iç ağdaki web sunucusuna kopyalayın" rehberi gerekir
- **kesit-powerbi** kurum kiti: Statik: Release'e dist zip + "iç ağdaki web sunucusuna kopyalayın" rehberi gerekir
- **kesit-istatistik** kurum kiti: Statik: Release'e dist zip + "iç ağdaki web sunucusuna kopyalayın" rehberi gerekir
- **kesit-excel** kurum kiti: Statik: Release'e dist zip + "iç ağdaki web sunucusuna kopyalayın" rehberi gerekir
- **ingilizce-ogrenme-atolyesi** kurum kiti: Statik: dist zip + iç ağ rehberi gerekir
- **ShiftFlow** kurum kiti: Windows paketi var; kurum dağıtım notu (sessiz kurulum, Intune) ve KURULUM.md yok
