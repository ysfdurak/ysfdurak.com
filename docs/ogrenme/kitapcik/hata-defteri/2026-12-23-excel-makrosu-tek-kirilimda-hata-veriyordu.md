<!-- bolum: Arayüz -->
### Excel makrosu tek kırılımda hata veriyordu
**Etiket:** proje=otopano · tarih=2026-12-23 · ciddiyet=yuksek · bulan=claude · uygulanir=masaustu
**Nerede:** Otopano `excel/src/Otooz.vba` › `OzChangeTable` (23 Aralık 2026)
**Ne oldu:** Gerçek Excel'de tek kırılımlı her özet "Type mismatch" (13) ile durdu. LibreOffice testleri yeşildi.
**Kök neden:** VBA'da `Or` ve `And` iki yanı da hesaplar. `d2 = 0 Or Len(OzKey(v2(i))) > 0` ikinci kırılım yokken boş diziye baktı. LibreOffice Basic bu hatayı hoş gördü.
**Nasıl yakalandı:** İzmir Büyükşehir'in askıda fatura verisiyle (22.479 satır) gerçek Excel'de elle deneme.
**Düzeltme:** Koşul ayrı bir değişkene alındı (otopano #16). Düzeltilmiş eklenti aynı Excel'de iki dilde çalıştı; sonuçlar bağımsız hesapla aynı.
**Kural:** VBA'da bir koşulun ikinci yanı, birincisi yanlışken geçersiz olabilecek bir değere bakmaz; iç içe If yazılır.
**Koruma:** `otopano/excel/test/kisa_devre.py`: aynı satırda varlık denetimi ile dizi ya da nesne okuyan And/Or'u bulur, her PR'da koşar; eski kodda kırmızı.
**Türdeş:** Bütçe makrosu aynı kuralla tarandı: tek bulgu yanlış alarm (uzunluk denetimi, boş değere bakmıyor), makro gerçek Excel'de çalıştı.
**Anahtar:** VBA, Type mismatch, 13, kısa devre, And, Or, LibreOffice, Otopano
