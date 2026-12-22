# İşleyiş turu: Emanet

Koddan çıkarıldı (22 Aralık 2026), **Yusuf henüz düzeltmedi**. Düzeltilen satırın sonuna "✔ Yusuf" ya da doğrusu yazılır. Rol adları `docs/ROLLER.md`. "yok" = kodda böyle bir kural bulunmadı.

## Kim ne yapar

| İş | Sahibi (hat, rol) | Gece / izin / ayrılışta kim | Onaylayan; gecikirse kime çıkar | Kodda nerede |
|---|---|---|---|---|
| Çağrı açma | BT dışındaki herkes, bölüm şefi dahil | Her saat | — | rol `talep` |
| Çağrıyı kime vereceğini seçme | Sistem (model + kurallar); lider yeniden atar | İzinli ve raporlu elenir, vardiyada olan seçilir; vardiyada kimse yoksa müsait en uygun kişi ve nedeni yazılır | Elle izinliye atamada gerekçe ister | `usta.yonlendir`, `izin_gerekcesi` |
| Çağrıyı çözme | Destek uzmanı (yalnız kendine atanan) | Vardiyadaki uzman | Açan onaylar; cevap vermezse 72 saat sonra kendiliğinden kapanır | `ONAY_BEKLEME_SAAT` |
| Yazılım ve yetki talebini onaylama | Çağrıyı açanın bölüm şefi | Şef izindeyken **yok**; şefi olmayan bölümde ve şefin kendi talebinde sistem yöneticisi | BT lideri hiçbir durumda onaylamaz | `yetki.onay_durumu` |
| Risk haritası, ölçüler, eğitim planı | BT ekip lideri (yalnız kendi ekibi) | yok | — | rol `lider` |
| Ayrılan kişinin devri | BT ekip lideri başlatır | Hesap ayrılışta kapanır | Devralan 3 çağrı kapatmadıysa uyarı ve tutanağa yazılır, engellemez | `devir.py` |
| İzin girme | BT ekip lideri | — | — | `/api/izin` |
| Otomatik çözümleri açma, kapama; kullanıcılar | Sistem yöneticisi | yok | — | rol `yonetici` |

## Veri

| Veri | Nereden gelir | Kim güncel tutar | Kurumda başka sistemde var mı (çift giriş) |
|---|---|---|---|
| Geçmiş çağrılar | CSV / Excel ya da servis masası dökümü | BT lideri | Kurumun çağrı sistemi varsa Emanet **ikinci çağrı ekranı** olur |
| Kişi, birim, vardiya | İçe aktarma | Sistem yöneticisi | **Çift giriş:** İK |
| İzin, rapor | Elle | BT lideri | **Çift giriş:** İK izin sistemi. Girilmezse çağrı izinli kişiye gider |
| Bölüm şefi | Kullanıcıda işaret | Sistem yöneticisi | Organizasyon şeması |

## Sayılar

| Ekrandaki sayı | Uygulamadaki tanım | Kurumdaki karşılığı | Fark varsa |
|---|---|---|---|
| Tek kişiye kalan konu | Konuyu yeterince çözmüş kişi sayısı ve payı | Yöneticinin "bunu bir tek o bilir" dediği | Yusuf iki üç konuyu bu gözle sınasın |
| Model başarımı | Önerilen konunun doğru çıkma oranı | Yok | — |
| Öğrenme süresi | Konu başına saat (alan uzmanı tablosu) | ? | Lider değiştirebilir |

## Çok depo

**Var:** uzman ve lider hesabına depo verilirse yalnız o deponun çağrılarını ve kişilerini görür; verilmezse hepsini. Tesis bilgisi yönlendirmeyi de etkiler.

## Açık sorular (Yusuf'a)

1. Bölüm şefi izindeyken onay kime geçer? Bugün bekliyor.
2. BT'de gece vardiyasında uzman var mı, nöbet mi var? Yönlendirme bunu bilmeli.
3. Risk haritasını İK da görmeli mi (yedekleme planı açısından)?
