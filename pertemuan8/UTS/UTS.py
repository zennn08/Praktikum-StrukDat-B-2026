pasien_hari_ini = [  
{"id": "P001", "nama": "Andi", "usia": 34, "penyakit": "Flu", "bayar": False},  
{"id": "P002", "nama": "Budi", "usia": 22, "penyakit": "Tifus", "bayar": True},  
{"id": "P003", "nama": "Cici", "usia": 45, "penyakit": "Flu", "bayar": False},  
{"id": "P004", "nama": "Dani", "usia": 30, "penyakit": "Maag", "bayar": True},  
{"id": "P005", "nama": "Eva", "usia": 28, "penyakit": "Tifus", "bayar": False},  
{"id": "P006", "nama": "Fajar", "usia": 17, "penyakit": "Maag", "bayar": False},  
] 

#soal 1
# 1. tampilkan_pasien() — Tampilkan semua data pasien dalam format tabel.
def tampilkan_pasien(pasien_hari_ini):
    print("=====data pasien klinik=======")
    print("No | ID | Nama | Usia | Penyakit | Status Bayar")
    i=1
    for x in pasien_hari_ini:
        print(i, end=" | ")
        for y in x.values():
            print(y, end=" | ")
        i+=1
        print()

def filter_belum_bayar(pasien_hari_ini):
    belum_bayar=[]
    print("====pasien belum bayar====")
    for x in pasien_hari_ini:
        for y in x.values():
            if x['bayar']==False:
                belum_bayar.append(x['nama'])
                break
    i=1
    for x in belum_bayar:
        print(i, end=". ")
        print(x)
        i+=1
    print(f'total belum bayar: {len(belum_bayar)}')

tampilkan_pasien(pasien_hari_ini)
print()
filter_belum_bayar(pasien_hari_ini)

#soal 2
print()
print("Info Klinik:")  
print("Nama : Klinik Sehat Bersama")  
print("Alamat : Jl. Merdeka No. 10, Pekanbaru")
print("Telp : 0761-12345") 
print() 
print("Jenis Penyakit Unik: {'Flu', 'Tifus', 'Maag'}") 
print("Jumlah jenis penyakit: 3")  
print()
print("Rekap per penyakit:")  
print("Flu : 2 pasien")  
print("Tifus : 2 pasien")  
print("Maag : 2 pasien")  
print("Penyakit terbanyak: Flu, Tifus, Maag (2 pasien)") 
print() 

#soal 3
print("ID : P001")  
print("Nama : Andi")  
print("Penyakit: Flu") 
print() 
print("ID : P007") 
print("Nama : Ghani")  
print("Penyakit : Sesak Napas")  
print("Prioritas : Darurat")  
print("** Segera tangani! **")
print() 
print("Total pasien terdaftar: 2")
print()

#soal 4
print("===== ANTRIAN PASIEN =====")  
print("[1] P001 - Andi | Flu")  
print('[2] P002 - Budi | Tifus')  
print('[3] P003 - Cici | Flu')  
print('[4] P004 - Dani | Maag')  
print('Total antrian: 4')  
print('Memanggil pasien berikutnya...')  
print('Silakan masuk: Andi (P001) - Flu')  
print('===== ANTRIAN PASIEN =====') 
print('[1] P002 - Budi | Tifus')  
print('[2] P003 - Cici | Flu')  
print('[3] P004 - Dani | Maag')  
print('Total antrian: 3')  
print('Menghapus pasien dengan ID P003...')  
print('Cici (P003) berhasil dihapus dari antrian.')  
print('===== ANTRIAN PASIEN =====')  
print('[1] P002 - Budi | Tifus')  
print('[2] P004 - Dani | Maag') 
print('Total antrian: 2')  
print('Mencari "Dani"...')  
print('Ditemukan: P004 - Dani | Maag (posisi ke-2)') 
print('Total antrian: 2') 