# İzlenme kuralları (bütün kanallar için ortak)

1. **Konu:** tanıdık bir marka + tek ölümcül karar.
2. **Başlık:** tek merak sorusu ya da tek somut sonuç. Önemli söz ilk 50 karakterde. Videoda olmayan bir şey vaat edilmez.
3. Aynı başlık kalıbı art arda iki videoda kullanılmaz.
4. **İlk cümle** izleyiciyi karar anına koyar; selamlama yok.
5. Girişte sorulan soru videonun sonunda cevaplanır.
6. **Küçük resim:** tek nesne, en çok 3–4 kelime.
7. Her gün konu, kurgu ve renk değişir. YouTube, birbirinin aynısı (şablon) videolar yükleyen kanalların gelirini kapatabiliyor.

Rakamlar ve alıntılar kaynaklı kalır. Mahkeme kararı yoksa "raporlara göre" ya da "anlatılana göre" denir.

## Şirket Mezarlığı'nda uygulama
- 6. gün ve sonrasındaki Short başlıklarından zayıf olanlar `yukleme/titles.json` dosyasında yeniden yazıldı (42 başlık). `meta.py` bu dosyayı otomatik kullanır.
  - Düzeltilenler: yarıda kesilen ("…"), iki noktayla biten ve "Bir soru:" / "Dürüst ol:" kalıbıyla başlayan başlıklar.
  - Yeni başlıklar yalnızca videoda zaten söylenen bilgiyi kullanır.
- Açıklamalar videonun ilk üç cümlesinden üretiliyor, değiştirilmedi.
- Yayındaki ve planlanmış videolara (1–5. günler), yükleme saatlerine ve videoların kendisine dokunulmadı.
- Kanal sahibinin kararı: uzun videolar sabit "Mezarlıkta bugün yeni bir taş var." açılışıyla kalır. Bu cümle kanalın imzasıdır ve 4. kurala istisnadır.
