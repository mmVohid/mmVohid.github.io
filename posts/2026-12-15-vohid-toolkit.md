# Vohid TOOLKIT: Windows uchun o‘zim yozgan vositalar to‘plami

Windows'da har kuni bir xil ishlarni qo‘lda qilaverish menga yoqmaydi. Port band bo‘lib qoladi, `.env` faylda biror o‘zgaruvchi unutiladi, tizim sozlamalari uchun har safar bir nechta oynani ochishga to‘g‘ri keladi. Shuning uchun bularning hammasini bitta menyuga yig‘dim. Shu tariqa **Vohid TOOLKIT** paydo bo‘ldi.

## Qanday boshlandi

Birinchi versiya bitta `TOOLKIT.bat` fayl edi: oddiy menyu, bir nechta amal, UZ va EN interfeys. Bitta fayl ishlatish uchun qulay: yuklab olasiz va ishga tushirasiz. Lekin funksiya ko‘paygani sari fayl kattalashib, tushunish qiyinlashdi.

## Nega modullarga bo‘ldim

Ikkinchi versiyada loyihani qayta qurdim. Endi tuzilma shunday:

- **Batch** foydalanuvchi bilan gaplashadi: menyu, tanlov, natijani ko‘rsatish.
- **PowerShell modullari** asosiy ishni bajaradi.
- Har bir imkoniyat `modules/` papkasidagi alohida modul.

Bunday bo‘linish yangi imkoniyat qo‘shishni osonlashtiradi: yangi modul yozasiz va menyuga ulaysiz, qolgan kodga tegmaysiz.

Yana bir qoida: **administrator huquqi faqat kerak bo‘lganda so‘raladi**. Port ro‘yxatini ko‘rish uchun UAC oynasi chiqishi shart emas.

## Hozir nimalar bor

- **Port va lokal servislar menejeri.** Qaysi port qaysi dastur band qilganini ko‘rsatadi. Backend ishlab chiqayotganda bu eng ko‘p kerak bo‘ladigan narsa.
- **`.env` tekshiruvchi.** Muhit fayllaridagi xatolarni ishga tushirishdan oldin topadi.

## Keyingi rejalar

- git changelog yaratuvchi (v2.2)
- tizim tozalagich (v2.3)

## Sifat

Loyihada GitHub Actions orqali Pester testlari ishlaydi, qo‘lda tekshirish ro‘yxati ham bor. Litsenziya: MIT. README o‘zbek va ingliz tillarida.

## Nimani o‘rgandim

1. Kichik vositani ham boshidan modul qilib yozgan ma’qul. Keyin bo‘lib chiqish ko‘proq vaqt oladi.
2. Foydalanuvchiga huquq kerak bo‘lganda so‘rash, boshida hammasini so‘rashdan yaxshiroq.
3. Test bo‘lmasa, har bir yangi versiyadan keyin qo‘rqib yurasiz.

Loyiha ochiq, [GitHub profilimda](https://github.com/mmVohid) topish mumkin. Fikr yoki g‘oyangiz bo‘lsa, [Telegram](https://t.me/mmVohid) orqali yozing.
