# Perbandingan DFS dan BFS pada Labirin

Program ini digunakan untuk membandingkan algoritma **Depth First Search (DFS)** dan **Breadth First Search (BFS)** dalam menyelesaikan labirin berbasis grid. Program dapat membangkitkan labirin secara acak, menampilkan jalur hasil pencarian, serta membandingkan panjang jalur, jumlah simpul yang dikunjungi, dan waktu eksekusi kedua algoritma.

## Requirements

Pastikan Python sudah terpasang di komputer. Cek versi Python dengan perintah:

```bash
python --version
```

atau:

```bash
python3 --version
```

Program ini tidak membutuhkan library tambahan karena hanya menggunakan library bawaan Python.

## Cara Menjalankan Program

1. Simpan kode program dalam file bernama `maze_compare.py`.
2. Buka terminal atau command prompt pada folder tempat file disimpan.
3. Jalankan program dengan perintah:

```bash
python maze_compare.py
```

Jika tidak bisa, gunakan:

```bash
python3 maze_compare.py
```

## Cara Menggunakan Program

Setelah program dijalankan, pengguna akan diminta memasukkan:

````
Masukkan jumlah baris maze: 10
Masukkan jumlah kolom maze: 10
Masukkan kepadatan rintangan (%), contoh 20: 20
````

Setelah itu, program akan menampilkan maze awal dan menu:

````
1. Jalankan DFS
2. Jalankan BFS
3. Tampilkan perbandingan akhir
4. Keluar
````

## Keterangan Simbol

| Simbol | Keterangan |
|--------|------------|
| `S` | Titik awal |
| `G` | Titik tujuan |
| `.` | Jalur yang dapat dilalui |
| `#` | Rintangan atau dinding |
| `*` | Jalur solusi yang ditemukan algoritma |

## Output Program

Program akan menampilkan:

- Jalur ditemukan
- Panjang jalur
- Jumlah simpul yang dikunjungi
- Waktu eksekusi
- Visualisasi lintasan pada maze

Contoh output:

````
=== HASIL BFS ===
Jalur ditemukan   : True
Panjang jalur     : 19
Simpul dikunjungi : 87
Waktu eksekusi    : 0.00021520 detik
````

## Catatan

Nilai kepadatan rintangan dimasukkan dalam bentuk persen. Misalnya, input `20` berarti sekitar 20% sel dalam maze akan menjadi rintangan. Karena maze dibuat secara acak, bentuk maze dapat berbeda jika nilai seed pada program diubah.
