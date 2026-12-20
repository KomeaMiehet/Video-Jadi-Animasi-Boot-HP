# Video Jadi Animasi Boot HP Android

Skrip Python buat nyulap file video jadi animasi boot Android. Alurnya simpel: video dipecah jadi frame **JPG**, lalu dibagi ke folder `part0` dan `part1` (karena di sini cuma pakai 2 video), dibuatin `desc.txt`, lalu di-zip pakai mode **store** (tanpa kompresi).

## Kenapa JPG, bukan PNG?

Setelah dites, HP saya aman baca frame JPG di dalam zip dan bonusnya, ukuran file jauh lebih enteng dibanding PNG.

## Yang Perlu Saya Atur di Skrip

Sebelum jalanin skripnya, sesuaikan beberapa bagian ini:

* **Resolusi (lebar & tinggi):** atur ukuran frame sesuai layar HP.
* **FPS:** jumlah gambar per detik.
* **Kualitas JPG:** makin kecil angkanya, makin tajam hasilnya (tapi ukuran file ikut membengkak).
* **Nama & lokasi video:** samakan nama 2 file video di skrip, lalu taruh keduanya di folder yang sama dengan file Python.

> ⚠️ **Catatan Backup Pribadi:** Repo ini memang sengaja saya buat untuk nyimpen konfigurasi pribadi (makanya 2 file videonya ikut di-upload). Kalau kamu nge-clone dan nemu kendala atau error, **do it with your own risk** ya.

## Puji dan Syukur

Segala puji bagi Allah SWT, Tuhan Semesta Alam, atas rahmat dan kemudahan-Nya sehingga skrip ini bisa selesai dan berfungsi.
