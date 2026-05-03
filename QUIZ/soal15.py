"""Deskripsi: 
Gabungkan semua komponen dari soal 1 hingga 4 menjadi satu program lengkap PyBook 
Store dengan menu interaktif berbasis teks. Pada soal ini, semua fungsi dan prosedur yang 
telah dibuat di soal1.py hingga soal4.py ditulis ulang dan digabungkan dalam satu file 
soal5.py. 

Ketentuan Program: 
Program menampilkan menu berikut dan berjalan dalam perulangan hingga user memilih 
menu 5: 
=== PyBook Store === 
1. Tambah Buku 
2. Tampilkan Semua Buku 
3. Beli Buku 
4. Laporan Penjualan 
5. Keluar 
1. Menu 1 - Tambah Buku: Gunakan fungsi tambah_buku() dan simpan hasilnya ke 
dalam list katalog. 
2. Menu 2 - Tampilkan Semua Buku: Tampilkan seluruh isi katalog dalam format 
tabel yang rapi menggunakan f-string. 
3. Menu 3 - Beli Buku: Gunakan prosedur proses_transaksi(). Simpan setiap 
transaksi berhasil sebagai tuple (nama_buku, jumlah, total) ke list log_transaksi. 
4. Menu 4 - Laporan Penjualan: Iterasi log_transaksi, tampilkan total pemasukan 
keseluruhan dan buku terlaris menggunakan dictionary untuk menghitung 
frekuensi. 
5. Menu 5 - Keluar: Hentikan program dengan menampilkan pesan perpisahan 
kepada user."""


print('=== PyBook Store === ')
print('1. Tambah Buku ')
print('2. Tampilkan Semua Buku ')
print('3. Beli Buku ')
y = True

menu = int(input('masukkan menu (1-5): '))
while y:
    match(menu):
        case 1: menu == 1, y == False
        case 2: menu == 2, y == False
        case 3: menu == 3, y == False
        case 4: menu == 4, y == False
        case 5: menu == 5, y == False

