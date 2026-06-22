# 🧩Judul Challange : Deadline
![](https://img.shields.io/badge/category-cryptography-blue) ![](https://img.shields.io/badge/encryption-rsa-orange)
## 📰 Deskripsi
The key was generated in a rush, maybe too much of a rush. Can you find the weakness and recover the message?

- file : [chall.txt](./chall.txt)

## 🔓 Penyelesaian
Kalau kita lihat filenya, dan melihat nilai n, e dan c. Tidak ada yang aneh atau menyalahi aturan. Maka dari itu tebakan awal saya entah ini n nya ada di *factor db* atau bisa jadi nilai p dan qnya itu berdekatan sehingga bisa menggunakan *fungsi fermat factor* untuk mendapatkan p dan qnya.

Jadi pertama saya mencoba mencari di factor db tetapi tidak ada, dan lanjut mencoba *fermat factor*. Ternyata bisa, jadi karena dapat p dan q nya kita tinggal lanjut ke tahap dekripsi dan mendapatkan flagnya.

- flag : `ctffit{f3rm4t_f4ct0r1z4t10n_wh3n_pr1m3s_4r3_t00_cl0s3_t0g3th3r}`