def proses_transaksi(katalog, nama_buku, jumlah_beli):
    list=[]
    for x in katalog:
        if nama_buku == x['nama'].lower():
            if not x['stok'] == 0:
                print("buku ditemukan")
                list.append(x)
                return list
        else:
            print("buku tidak ditemukan")
katalog = [
{'nama': 'Belajar Python', 'harga': 75000, 'stok': 5},
{'nama': 'Struktur Data', 'harga': 95000, 'stok': 3},
{'nama': 'Algoritma Dasar', 'harga': 60000, 'stok': 8}, ]

nama_buku=str(input("masukkan nama buku: "))
jumlah_beli=int(input("masukkan jumlah beli: "))
