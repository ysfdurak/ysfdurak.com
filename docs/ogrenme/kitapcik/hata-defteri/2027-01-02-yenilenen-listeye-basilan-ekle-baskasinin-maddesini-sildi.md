<!-- bolum: Arayüz -->
### Yenilenen listeye basılan "ekle" başkasının maddesini sildi
**Etiket:** proje=ivme-oneri-kaizen · tarih=2027-01-02 · ciddiyet=yuksek · bulan=ci-test · uygulanir=worker
**Nerede:** ivme-oneri-kaizen `app/otomatik-kayit.tsx` → Tanımlar'daki kendiliğinden kaydedilen listeler ve "Uygula" bekleyen taslaklar
**Ne oldu:** Başka bir yöneticinin eklediği madde ekrana gelirken "ekle"ye basılırsa o madde sunucudan da siliniyordu. Biraz daha erken basılırsa kişinin kendi yeni satırı kayboluyordu.
**Kök neden:** Sunucudan gelen liste eldekiyle hemen birleşiyor, ekrana bir an sonra çiziliyordu. Arada basılan düğme hâlâ çizili olan eski listeyi değiştirip yazdı. Kayıt güncel sürüm numarasıyla gittiği için sunucu çakışma görmedi.
**Nasıl yakalandı:** #163 birleşince ana dalda tohumlu rastgele kayıt testi kırmızı oldu (tohum 1, kaybolan "Madde 1-5"). Zamanlamaya bağlı olduğu için önceki koşular yeşildi.
**Düzeltme:** ivme-oneri-kaizen#164: ekrandakinden türetilen değişiklik, henüz çizilmemiş birleşmeden de geçirilir. Birleşmiş taslak çizilmeden basılan "Uygula" gönderilmez, kişi yeni hâli görüp yeniden uygular.
**Kural:** Ekrandaki listeden türetilen değer, arada birleşmiş ama çizilmemiş veriyi ezmemelidir: değişiklik son hâle uygulanır. Sürüm numarası bunu yakalamaz, çünkü numara yeni, içerik eskidir.
**Koruma:** `ivme-oneri-kaizen/tests/ekran/kayit_kaybi_testi.py` › yenilenirken_basilan (çizimin her adımının arasında basar, gecikmeye bağlı değildir), `ivme-oneri-kaizen/tests/ekran/rastgele_kayit_testi.py`. ortak: yok: gelen kaydı ekrandakiyle birleştiren tek proje İvme
**Türdeş:** `git grep -E "useOtomatikKayit|ucluBirlestir|kayitGeldi|autosave"` ve eşitleme kodu okunarak bakıldı. ivme-oneri-kaizen@9cc27411ad: düzeltildi (#164) · aday_atolyesi@46b9f9460d: yok, `web/account-sync.js` çakışmada birleştirmez, durup kişiye sorar
**Anahtar:** otomatik kayıt, birleştirme, çizilmemiş durum, yarış, sürüm numarası, kayıp madde
