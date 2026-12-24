<!-- bolum: Güvenlik ve gizlilik -->
### Kör değerlendirme açıkken yönetici teslimi kimliği görerek puanlıyordu
**Etiket:** proje=aday_atolyesi · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** aday_atolyesi · `server/pilot-service.mjs` (`reviewGate`, `submissions`, `file`, `file-workspace`) (24 Aralık 2026)
**Ne oldu:** Kör ayar yalnız "değerlendirici" rolüne uygulanıyordu. Küçük kurumda yönetici aynı işi yaptığı için körlük tam orada işlemiyordu.
**Kök neden:** Gizleme role bağlandı (`!admin`), yapılan işe değil. Yönetici atama için kimliği görmeli, puanlarken görmemeli.
**Nasıl yakalandı:** Denetimde rol koşulu okundu, yöneticinin atanmamış teslimi puanlayabildiği görüldü.
**Düzeltme:** Kör ayarda yönetici önce kendine atar; o vaka zinciri geri bildirim yayımlanana kadar onda da takma adla görünür. Liste, dosya adı, çalışma alanı ve arama birlikte kapandı.
**Kural:** Gizleme kuralı role değil, kişinin o anda yaptığı işe bağlanır; liste, dosya, arama ve zincir birlikte denetlenir.
**Koruma:** `tests/check-kor-yonetici.mjs` (CI: npm test)
**Türdeş:** Aynı servisteki dört okuma yolu tarandı. Aramada gizli teslimin e-postayla bulunabildiği bu sırada fark edilip kapatıldı. Öteki depolarda kör değerlendirme aranmadı.
**Anahtar:** kör değerlendirme, yönetici, takma ad, rol, arama sızıntısı
