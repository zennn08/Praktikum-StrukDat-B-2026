"""1. Buat fungsi cari_buku(katalog, keyword) yang mencari buku berdasarkan 
keyword, yaitu substring dari nama buku yang bersifat case-insensitive. 
2. Fungsi mengembalikan list semua buku yang sesuai dengan keyword tersebut. 
3. Jika tidak ada buku yang ditemukan, kembalikan list kosong dan tampilkan pesan: 
"Buku tidak ditemukan." 
4. Di program utama, minta user memasukkan keyword pencarian dan tampilkan 
hasilnya dengan format yang rapi."""

katalog = [ 
{'nama': 'Belajar Python',  'harga': 75000, 'stok': 5}, 
{'nama': 'Struktur Data',   'harga': 95000, 'stok': 3}, 
{'nama': 'Algoritma Dasar', 'harga': 60000, 'stok': 8}, 
] 


def cari_buku (katalog, keyword):
    keyword = keyword.insert()


list = []

# for i in katalog.values():
#     if keyword in i['nama'].insert():
#         list.append(i)
