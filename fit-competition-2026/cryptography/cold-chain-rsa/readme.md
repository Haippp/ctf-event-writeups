# 🧩Judul Challange : Deadline
![](https://img.shields.io/badge/category-cryptography-blue) ![](https://img.shields.io/badge/encryption-rsa-orange)
## 📰 Deskripsi
Mercy Relief's cold-chain service RSA-encrypts each vaccine batch authorization token. A field auditor leaked one token (n, e, c) in coldchain_token.json. Word is the key service was rushed and its prime generator was... not careful. Recover the plaintext token (the flag).

- file : [coldchain_token.json](./coldchain_token.json)

## 🔓 Penyelesaian
Pada challange ini analisanya sama seperti pada [challange deadline](../deadline/), karena tidak ada di factor db dan saya langsung coba fermat factor dan ternyata berhasil juga dan mendapatkan flagnya.

- flag : `ctffit{c0ld_ch41n_rs4_k33ps_v4cc1n3s_s4f3}`