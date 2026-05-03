"""Buat class 
berikut:
Class Pasien:
- Atribut private: __id, __nama, __penyakit
- Getter untuk setiap atribut
- Method tampilkan_info()
- Method static hitung_pasien() -> mengembalikan total objek Pasien yang sudah dibuat (gunakan class variable sebagai counter)

Class PasienPrioritas (turunan Pasien):
- Tambahkan atribut: prioritas ("Darurat" / "Biasa")
- Override tampilkan_info() untuk menyertakan info prioritas
- Jika prioritas = "Darurat", tampilkan pesan peringatan:
"** Segera tangani! **" """

class Pasien:
    def __init__(self, id, nama, penyakit):
        self.__id = id,
        self.__nama = nama,
        self.__penyakit = penyakit

    def getter(self, id, nama, penyakit):
        self.__id = id,
        self.__nama = nama,
        self.__penyakit = penyakit

    def tampilkan_info():
        pass

class PasienPrioritas(Pasien):
    def __init__(self, id, nama, penyakit):
        super().__init__(id, nama, penyakit)

    def prioritas():
        pass

    def tampilkan_info():
        pass