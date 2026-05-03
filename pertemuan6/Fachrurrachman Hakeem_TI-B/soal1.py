def tambah_buku(nama, harga, stok):
    if harga < 1  or stok <0 :
        print("input tidak valid")
        return None
    else:
        return {"nama":nama, "harga":harga, "stok":stok}

list_buku =[]
i = 0
while i < 3:
    nama=str(input("masukkan nama buku: "))
    harga=float(input("masukkan harga buku: "))
    stok=int(input("masukkan stok buku: "))
    list_buku.append(tambah_buku(nama, harga, stok))
    i+=1

print("list buku")
for x in list_buku:
    print(x)



    

