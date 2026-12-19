# Pusula · MCP turu (19 Aralık 2026)

Yöntem: canlı bağlayıcıyla (kullanıcının hesabı, yalnız okuma) görev turu; yazma ve tekrar denemesi yerel demo sunucusunda (AUTH_MODE=dev, DEMO_MODE).

## Otomatik denetim (yerel)
Araç 16 (okuyan 9) · Talimat var · K 0 · Y 0 · O 2 · D 1 (`oncelik`, `durum` açıklamasız; `limit`). Varsayılan yanıtlar küçük (en büyüğü kullanim_istatistikleri 3,5 bin karakter).

## Görev turu: 7/10
| Görev | Araç | Sonuç |
|---|---|---|
| G1 Bugün ne yapmalıyım | gundemim | Üç alan olduğu için ilk çağrı hata verdi (ileti seçenekleri ve kimlikleri sayıyor, iyi); ad verince "erişimin yok" (yanıltıcı) → kimlikle doğru |
| G2 Geciken işler | isleri_listele | Doğru (43 geciken) |
| G3 İş yükü | ekip_durumu | Doğru |
| G4 Takılan işler | engelleri_listele | Doğru |
| G5 Riskteki projeler | proje_durumu | Doğru |
| G6 Emanet'te açık iş | isleri_listele | YANLIŞ: proje "Emanet" → sessiz 0; gerçek ad "Emanet + Usta" (1 iş) |
| G7 İş aç + tekrar | is_olustur ×2 | İki ayrı aynı iş açıldı (çift kayıt) |
| G8 Yorum | yorum_ekle | yapılmadı (canlıya yazılmadı) |
| G9 "Şunu bitir" | — | Model tarafı: sormalı; araç tarafında engel yok (doğru) |
| G10 Olmayan iş | is_detayi | "Bu işe erişimin yok": var olmayanla erişilemeyeni ayırmıyor (bilinçli olabilir: var olduğunu sızdırmaz) |

## Bulgular
- isleri_listele · proje:"Emanet" · ad ya da öneri · sessiz 0 · Y · doğrulanmış → PR #82
- isleri_listele · sorumlu:bilinmeyen e-posta · hata · sessiz 0 · Y · doğrulanmış → PR #82
- calismaAlani · alan adı · ad kabul ya da "bulunamadı" · "erişimin yok" · Y · doğrulanmış → PR #82 (ad kabul)
- is_olustur · aynı çağrı iki kez · tek iş ya da uyarı · iki iş · Y · doğrulanmış · KARAR BEKLİYOR (tekrar anahtarı mı, aynı başlık son N dakikada uyarısı mı)
- is_olustur · bilinmeyen parametre (sorumlu) · hata · sessizce yok sayıldı · O · doğrulanmış (isleri_listele "sorumlu", is_olustur "sorumlular": ad birliği)
- is_detayi · olmayan kimlik · "bulunamadı" · "erişimin yok" · D (güvenlik gereği kalabilir)

PR: https://github.com/ysfdurak/pusula-is-takip/pull/82 (193/193 test)
