# İşleyiş turu: Pusula

Koddan çıkarıldı (22 Aralık 2026), **Yusuf henüz düzeltmedi**. Düzeltilen satırın sonuna "✔ Yusuf" ya da doğrusu yazılır. Rol adları `docs/ROLLER.md`. "yok" = kodda böyle bir kural bulunmadı. Pusula bir hatta bağlı değildir; rollerin kurumdaki karşılığı öneridir.

## Kim ne yapar

| İş | Sahibi (rol → kurumdaki karşılığı) | Gece / izin / ayrılışta kim | Onaylayan; gecikirse kime çıkar | Kodda nerede |
|---|---|---|---|---|
| İş açma | Görüntüleyici dışında herkes | — | — | `workspaceService` |
| Sorumlu atama ve değiştirme | Ekip lideri (takım lideri), koordinatör, alan yöneticisi; sahipsiz işi üye kendine alır | İzin bilgisi **yok**: izindeki kişiye iş atanabilir | — | `canManageTask` |
| Durum değiştirme | Sorumlu, koordinatör, ekip lideri, alan yöneticisi | Lider ya da koordinatör | — | `canChangeStatus` |
| Kabul ölçütünü doğrulama | Ekip lideri, koordinatör, alan yöneticisi | Aynı | İşi yöneten sorumluysa kendi doğrular, "ikinci göz yok" yazar | `VERIFY_DENIED`, `selfVerified` |
| Termin değiştirme | İşi yöneten, gerekçeyle | — | İlk termin saklanır | `dueRevisionCount` |
| Geciken işi izleme | Ekip lideri (kendi ekibi) | Sabah özeti e-postası | Üst kademeye kendiliğinden çıkış **yok** | `mail/digest.js` |
| Ekip lideri atama, iş silme, üye ekleme | Alan yöneticisi | yok | Yetki geçmişinde | `LEAD_DENIED`, `DELETE_DENIED` |

## Veri

| Veri | Nereden gelir | Kim güncel tutar | Kurumda başka sistemde var mı (çift giriş) |
|---|---|---|---|
| Kişiler | Microsoft / Google girişi ve üye ekleme | Alan yöneticisi | Rehber; ayrılan kişi girişten düşer, açık işleri "sahipsiz" sayılır |
| Ekipler | Elle | Alan yöneticisi | Organizasyon şeması |
| İşler | Elle, Claude (MCP), Excel | Herkes | **Çift giriş riski:** WhatsApp'tan gelen iş ayrıca yazılır |
| Harcanan süre | Sayaç, elle | Sorumlu | Puantaj değil |

## Sayılar

| Ekrandaki sayı | Uygulamadaki tanım | Kurumdaki karşılığı | Fark varsa |
|---|---|---|---|
| Geciken | Termini geçmiş, bitmemiş ve iptal edilmemiş iş | Aynı | Termin revize edilirse düşer; ilk termine göre ayrıca sayılır |
| Zamanında biten | Son termine ve ilk termine göre iki ayrı oran | Genelde tek oran | İkisi de gösterilir |
| Yüklü kişi | Açık işi medyanın 1,5 katını ve medyan + 2'yi aşan (en az 3 kişilik ekipte) | His | Adet sayar, işin büyüklüğünü değil |
| Sahipsiz | Etkin sorumlusu olmayan iş | — | — |

## Çok depo

Çalışma alanı ayırır: her ekip ya da depo ayrı alan olabilir. Alanlar arası ortak görünüm **yok**; iki depoyu izleyen müdür alan değiştirir.

## Açık sorular (Yusuf'a)

1. Vardiyalı ekipte iş kişiye mi verilir, vardiyaya mı? Bugün yalnız kişiye.
2. Geciken iş kaç gün sonra yöneticiye çıkmalı, yoksa sabah özeti yeterli mi?
3. İzindeki kişiye atarken uyarı ister misin? Bunun için izin bilgisini birinin girmesi gerekir.
