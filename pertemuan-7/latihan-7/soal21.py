"""Skenario: Di sebuah rumah sakit, pasien datang dengan tingkat urgensi yang berbeda. Secara
default, pasien baru akan mengantre di belakang. Namun, jika ada pasien "Darurat", mereka harus
disisipkan di posisi tertentu (misalnya posisi ke-2) agar segera ditangani setelah pasien pertama
yang sedang diperiksa.
Data Awal (Antrean saat ini): ["Pasien A (Stabil)", "Pasien B (Stabil)", "Pasien C (Stabil)"]

Tugas 1: Implementasi pada List Array
Gunakan list bawaan Python antrean_array.
1. Buat list antrean_array dengan data awal di atas.
2. Buat fungsi sisipkan_pasien_darurat_array(nama_pasien, posisi):
o Gunakan metode .insert(posisi - 1, nama_pasien).
o Analisis: Apa yang terjadi pada pasien di belakangnya saat pasien baru masuk di
tengah?
3. Cetak antrean akhir."""

#1
antrean_array = ["Pasien A (Stabil)", "Pasien B (Stabil)", "Pasien C (Stabil)"]

#2
def sisipkan_pasien_darurat_array(nama_pasien, posisi):
    antrean_array.insert(posisi - 1, nama_pasien)
    return antrean_array

print(sisipkan_pasien_darurat_array('pija (darurat)', 1))

"""
saat pasien baru dimasukkan ke tengah tengah antrean, 
pasien yang berada di belakangnya akan mundur satu urutan.
misalnya pada contoh diatas, karena pasien baru disisipkan ke antren no 1,
maka pasien baru tersebut akan masuk ke antrean pertama (atau indeks ke 0 karena posisi - 1= 0).
kemudian pasien yang sebelumnya berada di antrean pertama akan mundur ke antrean kedua, dan begitu seterusnya.
"""
#3
print(antrean_array[-1])