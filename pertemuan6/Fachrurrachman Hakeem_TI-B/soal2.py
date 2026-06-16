def cari_buku(katalog, keyword):
    list=[]
    for x in katalog:
        if keyword.find(x['nama'].lower()):
            print("buku ditemukan")
            list.append(x)
            return list
        else:
            print("buku tidak ditemukan")
    
katalog = [{'nama': 'Belajar Python', 'harga': 75000, 'stok': 5},
            {'nama': 'Struktur Data', 'harga': 95000, 'stok': 3},
            {'nama': 'Algoritma Dasar', 'harga': 60000, 'stok': 8}, ]


keyword=str(input("masukkan keyword pencarian: "))
print(cari_buku(katalog, keyword))
