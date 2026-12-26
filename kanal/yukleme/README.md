# YouTube yükleme araçları

Her gün o günün 6 videosunu YouTube Data API ile yükler ve zamanlar.

- `auth.py`: Google girişi (google.com/device kodu). `client.json` (`{"id":..., "secret":...}`) gerekir, repoya girmez.
- `meta.py`: gün numarasına (1–28) göre başlık, açıklama, etiket, bölüm listesi.
- `publish.py <gün> <YYYY-MM-DD> [saatler]`: yükler ve zamanlar. Saatler slot sırasıyla verilir: biliyor muydun, şok rakam, kötü karar, uzun, fragman, tartışma.
- `uploads.json`: yüklenen video kimlikleri.

Takvim: 1. gün (Nokia) 22 Aralık 2026. N. gün = 22 Aralık + (N-1) gün.
Günlük saatler (Türkiye): 11:30, 12:30, 16:00, 19:00 (uzun), 21:00, 23:00.
Kota Türkiye saatiyle 11:00'de sıfırlanır ve günde yaklaşık 6 yüklemeye yeter.
