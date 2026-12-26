# Şirket Mezarlığı: 4. hafta

35 Short ve 7 uzun video var: 7 gün, her gün 5 Short ve 1 uzun video. Dosya adları şöyle okunur: `şirket-saat-tür.mp4`. Gün 1 Pan Am, Gün 2 Polaroid, Gün 3 Sears, Gün 4 Concorde, Gün 5 Saab, Gün 6 Daewoo, Gün 7 Lehman Brothers.

| Saat  | Tür             | Önerilen başlık kalıbı                                 |
|-------|-----------------|--------------------------------------------------------|
| 08:30 | Biliyor muydun  | `<Şirket> hakkında kimsenin bilmediği şey 🪦 #shorts`   |
| 12:30 | Şok rakam       | `<Rakam>: <Şirket>'nın çöküşü tek rakamda #shorts`      |
| 16:00 | Kötü karar      | `<Şirket>'nın en pahalı kararı #shorts`                 |
| 19:00 | Uzun video      | SEO paketindeki başlık (`<şirket>-1900-uzun.mp4`)        |
| 21:00 | Fragman         | `<Şirket> nasıl öldü? Tam hikâye kanalda #shorts`       |
| 23:00 | Tartışma        | `Sen olsan ne yapardın? #shorts`                        |

## Dosyalar

| Gün | 08:30 | 12:30 | 16:00 | 21:00 | 23:00 |
|-----|-------|-------|-------|-------|-------|
| 1 | `panam-0830-biliyor-muydun.mp4` | `panam-1230-sok-rakam.mp4` | `panam-1600-kotu-karar.mp4` | `panam-2100-fragman.mp4` | `panam-2300-tartisma.mp4` |
| 2 | `polaroid-0830-biliyor-muydun.mp4` | `polaroid-1230-sok-rakam.mp4` | `polaroid-1600-kotu-karar.mp4` | `polaroid-2100-fragman.mp4` | `polaroid-2300-tartisma.mp4` |
| 3 | `sears-0830-biliyor-muydun.mp4` | `sears-1230-sok-rakam.mp4` | `sears-1600-kotu-karar.mp4` | `sears-2100-fragman.mp4` | `sears-2300-tartisma.mp4` |
| 4 | `concorde-0830-biliyor-muydun.mp4` | `concorde-1230-sok-rakam.mp4` | `concorde-1600-kotu-karar.mp4` | `concorde-2100-fragman.mp4` | `concorde-2300-tartisma.mp4` |
| 5 | `saab-0830-biliyor-muydun.mp4` | `saab-1230-sok-rakam.mp4` | `saab-1600-kotu-karar.mp4` | `saab-2100-fragman.mp4` | `saab-2300-tartisma.mp4` |
| 6 | `daewoo-0830-biliyor-muydun.mp4` | `daewoo-1230-sok-rakam.mp4` | `daewoo-1600-kotu-karar.mp4` | `daewoo-2100-fragman.mp4` | `daewoo-2300-tartisma.mp4` |
| 7 | `lehman-0830-biliyor-muydun.mp4` | `lehman-1230-sok-rakam.mp4` | `lehman-1600-kotu-karar.mp4` | `lehman-2100-fragman.mp4` | `lehman-2300-tartisma.mp4` |

## Uzun videolar (19:00, 16:9)

Her uzun videonun yanında iki dosya var: `-kucukresim.png` (1280×720 küçük resim) ve `-bolumler.txt` (açıklamaya yapıştırılacak bölüm zamanları).

| Gün | Video | Süre |
|-----|-------|------|
| 1 | `panam-1900-uzun.mp4` | 9:01 |
| 2 | `polaroid-1900-uzun.mp4` | 8:21 |
| 3 | `sears-1900-uzun.mp4` | 8:25 |
| 4 | `concorde-1900-uzun.mp4` | 8:39 |
| 5 | `saab-1900-uzun.mp4` | 8:12 |
| 6 | `daewoo-1900-uzun.mp4` | 8:08 |
| 7 | `lehman-1900-uzun.mp4` | 8:41 |

## Notlar

- 08:30 ve 21:00 Shortları akşam 19:00'daki uzun videoya yönlendiriyor. Uzun videoyu yüklemeden 21:00 ve 23:00 Shortlarını yayınlama.
- Seslendirme kesintisiz anlatımla yenilendi: Microsoft'un ücretsiz "Ahmet" sesi (edge-tts), normal hızda (+%0). Cümleler artık tek parça okunuyor, kelime kelime kesilmiyor. Para kazanma başvurusundan önce kendi sesinle yeniden seslendirmen yine de önerilir.
- Yabancı isimler (Pan Am, Juan Trippe, Lockerbie, Polaroid, Edwin Land, Sears, Roebuck, Kmart, Eddie Lampert, Concorde, Charles de Gaulle, Saab, Spyker, Daewoo, Kim Woo-choong, Lehman, Dick Fuld, Barclays, AIG vb.) sesin doğru okuması için Türkçe telaffuzla yazıldı. Yüklemeden önce özellikle bunları dinleyip kontrol et.
- Hukuki dikkat: Lockerbie saldırısındaki mahkûmiyet ve Daewoo'daki kesinleşmiş kararlar dışında iddialar "raporlara göre", "anlatılana göre" diliyle anlatılıyor; bu dil korunmalı.
- Saab uzun videosu, reklam arası eklenebilmesi için 8 dakikanın üstüne (8:12) uzatıldı.
- Videolar doorlessai/explainer-video motoruyla 30 fps olarak render edildi: Shortlar 1080×1920, uzun videolar 1920×1080. Ses -14 LUFS'e göre ayarlandı.
