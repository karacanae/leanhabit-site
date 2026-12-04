# Lean Habit: site

Gizlilik politikası ve destek sayfaları (GitHub Pages). Beş dil: Türkçe, English, Deutsch, Français, العربية.

- Adres: https://karacanae.github.io/leanhabit-site/
- Gizlilik: `/<dil>/privacy/`, Destek: `/<dil>/support/` (dil: tr, en, de, fr, ar)

Metinler `build.py` içindeki `CONTENT` sözlüğündedir. Değiştirdikten sonra tarihi (`UPDATED`) güncelle ve
`python3 build.py` çalıştır; HTML dosyaları yeniden üretilir. İletişim e-postası `CONTACT_EMAIL` alanına yazılır.

Sayfalar dışarıdan hiçbir şey yüklemez (yazı tipi, betik, analitik yok).

Uygulamanın kodu ayrı ve gizli bir depodadır; bu depo yalnızca bu sayfaları içerir.
