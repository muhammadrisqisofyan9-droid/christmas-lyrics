# Christmas Lyrics

Animasi lirik lagu natal di desktop, dibikin full dengan Tkinter — tanpa library animasi eksternal. Teks muncul satu per satu (typewriter), naik ke atas lalu memudar, sementara salju turun di belakangnya dengan ukuran, warna, dan goyangan acak.

## Fitur

- Lirik sinkron dengan timing manual per baris
- Efek typewriter per karakter
- Salju prosedural: ukuran, kecepatan, amplitudo goyangan, dan warna acak
- Menyesuaikan ukuran jendela saat di-resize

## Menjalankan

```bash
python merrycrismas.py
```

Cuma butuh Python 3 dan Tkinter (bawaan Python di Windows/macOS).

## Stack

- Python 3
- Tkinter (`tk.Canvas` + `after()` loop)
