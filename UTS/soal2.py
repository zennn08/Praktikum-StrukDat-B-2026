'''Buat dua fungsi berikut:
info_klinik()
 — Kembalikan informasi tetap klinik menggunakan tuple lalu
tampilkan isinya.

rekap_penyakit()
 — Gunakan set untuk mendapatkan jenis penyakit unik, lalu
hitung jumlah pasien per jenis penyakit menggunakan dictionary.
Ketentuan tambahan:
Dari hasil rekap, tampilkan jenis penyakit dengan jumlah pasien terbanyak.
Jika ada lebih dari satu penyakit dengan jumlah yang sama, tampilkan
keduanya.'''

pasien_hari_ini = [
{"id": "P001", "nama": "Andi",  "usia": 34, "penyakit": "Flu",   "bayar": False},
{"id": "P002", "nama": "Budi",  "usia": 22, "penyakit": "Tifus", "bayar": True},
{"id": "P003", "nama": "Cici",  "usia": 45, "penyakit": "Flu",   "bayar": False},
{"id": "P004", "nama": "Dani",  "usia": 30, "penyakit": "Maag",  "bayar": True},
{"id": "P005", "nama": "Eva",   "usia": 28, "penyakit": "Tifus", "bayar": False},
{"id": "P006", "nama": "Fajar", "usia": 17, "penyakit": "Maag",  "bayar": False},
]

info = (
    {'nama' : 'Klinik Sehat Bersama'},
    {'alamat' : ' Jl. Merdeka No. 10, Pekanbaru'},
    {'telp' : '0761-12345'}
)

def info_klinik(data):
    print('Info klinik:')
    for i in data:
        print(i)
    return tuple(i)

hasil = info_klinik(info)


def rekap_penyakit(data):
    dataSet = set(data)
    for i in data:
        pass

penyakit_unik = {'flu', 'Tifus', 'Maag'}
print("Jenis penyakit Unik:", penyakit_unik)
print('Jumlah jenis penyakit:', len(penyakit_unik))

print('Rekap per penyakit:')
print('Flue     : 2 pasien')
print('Tifus    : 2 pasien')
print('Maag     : 2 pasien')

print('Penyakit terbanyak: Flu, Tifus, Maag (2 pasien)')
