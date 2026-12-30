<!-- bolum: Arayüz -->
### Panelde bulguya basınca satıra gidildi ama klavye panelde kaldı
**Etiket:** proje=sorgu-haritasi · tarih=2026-12-30 · ciddiyet=orta · bulan=claude · uygulanir=masaustu
**Nerede:** sorgu-haritasi, `ssms-eklenti/src/Duzenleyici.cs` (SSMS 18; yayımlanmadan bulundu)
**Ne oldu:** İmleç doğru satıra gidiyordu; yazılan harfler sorguya düşmüyordu. SSMS 22'de sorun yoktu.
**Kök neden:** Odak tıklama sürerken veriliyordu; gömülü tarayıcı tıklama bitince geri alıyordu. SSMS 18'de düzenleyici ayrı bir pencere denetiminin içinde olduğundan WPF odağı da yetmiyordu.
**Nasıl yakalandı:** Gerçek SSMS'te fareyle bulguya basılıp klavyeyle yazıldı ve panelin yenilenmesi beklendi.
**Düzeltme:** Odak sorgu penceresine doğrudan, tıklama bittikten sonra bir kez daha verilir.
**Kural:** "Oraya git" eylemi imlecin yeriyle değil, ardından yazılan harfin nereye düştüğüyle denenir.
**Koruma:** sorgu-haritasi `tests/ekran/ssms_duman.py`, "yazınca panel yenilendi" adımı (SSMS 18 ve 22, `ssms-eklenti.yml`).
**Türdeş:** Gömülü tarayıcı kullanan başka portföy eklentisi yok.
**Anahtar:** WebView2, odak, klavye, SSMS
