# İşleyiş turu: Destek Merkezi

Koddan çıkarıldı (22 Aralık 2026), **Yusuf henüz düzeltmedi**. Düzeltilen satırın sonuna "✔ Yusuf" ya da doğrusu yazılır. Rol adları `docs/ROLLER.md`. "yok" = kodda böyle bir kural bulunmadı.

## Kim ne yapar

| İş | Sahibi (hat, rol) | Gece / izin / ayrılışta kim | Onaylayan; gecikirse kime çıkar | Kodda nerede |
|---|---|---|---|---|
| Destek kaydını girme | Veren bölümün yetkilisi (operasyon yöneticisi ya da takım lideri) | Kayıt sonradan girilebilir: varsayılan 7 gün geriye | Karşı bölüm | `support`, `writable` |
| Onay ya da ret | Karşı bölümün yetkilisi; kaydı giren ya da son düzenleyen onaylayamaz | Bölümde birden çok yetkili olabilir | 7 gün sonra sistem onaylar (kapatılabilir); 24 saat kala e-posta. Puantajla çelişen ya da ayrılmış kişili kayıt otomatik onaylanmaz | `decision`, `autoApprove` |
| Geri çekme, iptal | Veren bölüm; puantajla çelişende iki bölümden biri | — | Gerekçe | `resolve` |
| Puantaj yükleme | Sistem yöneticisi (pratikte İK ya da idari işler) | yok | Tek hatalı satırda dosya reddedilir | `import` |
| Uyumsuz desteği inceleme | Karşı bölüm yetkilisi ya da yönetici; giren inceleyemez | — | — | `resolve` |
| Kapanmış dönemi açma | Sistem yöneticisi | yok | Süreli, gerekçeli | `window` |
| Raporlara bakma | Rapor izleyicisi (kişi sıralamasını görmez), yönetici | — | — | `auditor` |
| Tanımlar, parametreler | Sistem yöneticisi | yok | — | `definition`, `settings` |

## Veri

| Veri | Nereden gelir | Kim güncel tutar | Kurumda başka sistemde var mı (çift giriş) |
|---|---|---|---|
| Personel, bölüm | Excel; bölüm değişikliği tarihli | Sistem yöneticisi | **Çift giriş:** İK |
| Puantaj | Excel | Sistem yöneticisi | PDKS'ten dosya olarak gelir, elle yazılmaz |
| Destek talebi | WhatsApp'tan gelir, sisteme sonradan yazılır | Veren bölüm | Talebin kendisi tutulmaz (karar) |
| Vardiya | Tanımlar | Sistem yöneticisi | — |

## Sayılar

| Ekrandaki sayı | Uygulamadaki tanım | Kurumdaki karşılığı | Fark varsa |
|---|---|---|---|
| Kesinleşen destek | Onaylı ve günü geçmiş kayıt | ? | — |
| Mesaili destek | Kişinin o günkü destek toplamının 7,5 saati aşan kısmı | Fazla mesai | Destek dışındaki mesaiyi bilmez, bordro sayısı değildir |
| Uyumsuz | Puantajda gelmemiş, çalıştığından fazla ya da başka vardiyada | Aynı | — |

## Çok depo

**Var:** lokasyon ve en çok 6 düzey hiyerarşi. Vardiya lokasyona bağlanabilir, dönem lokasyona göre açılabilir.

## Açık sorular (Yusuf'a)

1. Kaydı sahada kim giriyor: takım lideri mi, operasyon yöneticisi mi?
2. Yalnız veren bölüm giriyor. Alan bölüm girip verene onaylatabilmeli mi?
3. 7 gün sonra sistemin onaylaması sahada kabul görür mü?
