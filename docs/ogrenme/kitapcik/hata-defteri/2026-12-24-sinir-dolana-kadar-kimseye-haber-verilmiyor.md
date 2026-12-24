<!-- bolum: Sunucu, yük ve yayın -->
### Sınır dolana kadar kimseye haber verilmiyor
**Etiket:** proje=pusula-is-takip · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** pusula-is-takip `src/shared/workspaceService.js`, `src/shared/workspaceModel.js` (24 Aralık 2026)
**Ne oldu:** Bir alanda 2.000 aktif iş olunca yeni iş "en fazla 2000 aktif iş olabilir" hatasıyla reddediliyordu. Yaklaşırken hiçbir yerde uyarı yoktu.
**Kök neden:** Sınır yalnız kayıt anında denetleniyordu. Kapanan işler arşive gittiği için sınırın ancak kapatılmayan işlerle dolacağı düşünülmüş, bu durum yöneticiye gösterilmemişti.
**Nasıl yakalandı:** Portföy denetiminde alan 1.991 açık işe çıkarılıp 20 iş daha eklenince.
**Düzeltme:** 1.600 açık işte yöneticiye uyarı ve en eski açık işleri gösteren süzgeç. Sınır sayısı dört yerde ayrı yazılıydı, tek sabite bağlandı.
**Kural:** Dolunca işi durduran her sınırın bir uyarı eşiği ve ne yapılacağını gösteren bir yolu olur. Sınır sayısı tek yerde tanımlanır.
**Koruma:** tests/unit/olcek.test.js (açık iş sınırı)
**Türdeş:** Aynı depoda sınırın geçtiği dört yer (şema, kayıt, arşivden geri alma, tekrarlayan iş) aynı sabite alındı. Başka depoya bakılmadı.
**Anahtar:** sınır, kapasite, uyarı eşiği, 2000 iş, arşiv, yönetici
