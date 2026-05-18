
"""Buat dua fungsi berikut:
tampilkan_pasien()
 — Tampilkan semua data pasien dalam format tabel.
filter_belum_bayar()
 — Kembalikan list berisi nama-nama pasien yang belum
membayar, lalu tampilkan total jumlah mereka.
Ketentuan tambahan:
Urutkan hasil 
filter_belum_bayar()
 berdasarkan nama secara alfabetis AZ
sebelum ditampilkan. Gunakan metode sorting pada list, bukan library sort
tambahan.
Gunakan list comprehension untuk mengambil data pasien yang belum
bayar"""

pasien_hari_ini = [
{"id": "P001", "nama": "Andi",  "usia": 34, "penyakit": "Flu",   "bayar": False},
{"id": "P002", "nama": "Budi",  "usia": 22, "penyakit": "Tifus", "bayar": True},
{"id": "P003", "nama": "Cici",  "usia": 45, "penyakit": "Flu",   "bayar": False},
{"id": "P004", "nama": "Dani",  "usia": 30, "penyakit": "Maag",  "bayar": True},
{"id": "P005", "nama": "Eva",   "usia": 28, "penyakit": "Tifus", "bayar": False},
{"id": "P006", "nama": "Fajar", "usia": 17, "penyakit": "Maag",  "bayar": False},
]

def tampilkan_pasien(data):
    print('=== DATA PASIEN KLINIK ===')
    no = 1
    for i in data:
        print(f'No {no} | ID: {i['id']} | Nama: {i['nama']} | Usia: {i['usia']} | Penyakit: {i['penyakit']} | Status Bayar: {i['bayar']}')
        no += 1

hasil = tampilkan_pasien(pasien_hari_ini)

def filter_belum_bayar(data):
    print('=== PASIEN BELUM BAYAR ===')
    daftar_belum_lunas = []
    jumlah = 0
    for i in data:
        if i['bayar'] == False:
            daftar_belum_lunas.append(i['nama'])
            jumlah += 1
    print('Jumlah pasien yang belum membayar:', jumlah)
    return daftar_belum_lunas

hasil_bayar = print(filter_belum_bayar(pasien_hari_ini))

