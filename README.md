# mmVohid.github.io

Vohid'ning shaxsiy sayti (GitHub Pages). Tillar: UZ / EN.

## Post qo'shish

`posts/` papkasiga Markdown fayl qo'shing, nomi `YYYY-MM-DD-slug.md`:

- `posts/2026-12-20-mening-postim.md` — o'zbekcha
- `posts/2026-12-20-mening-postim.en.md` — inglizcha (ixtiyoriy)

Fayl `# Sarlavha` bilan boshlansin. Qo'llab-quvvatlanadi: `##` sarlavhalar, **qalin**, *kursiv*, `kod`, ``` kod bloklari, ro'yxatlar, `>` iqtibos, `---`, havolalar va rasmlar.

`main`'ga push qilinganda GitHub Action (`.github/workflows/posts-index.yml`) `posts/index.json` ni o'zi yangilaydi, sayt ro'yxatni shu fayldan o'qiydi. Fayl bo'lmasa yoki o'qilmasa, sayt GitHub API'ga qaytadi (u 10 daqiqa eslab qolinadi). `index.json` ni qo'lda tahrirlash shart emas.
