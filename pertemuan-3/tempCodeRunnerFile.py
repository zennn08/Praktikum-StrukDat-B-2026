#modifikasi properti class menggunakan notasi titik
class Hewan:
    jenis = "peliharaan" #properti class

    def __init__(self, nama):
        self.nama = nama #properti instance

h1 = Hewan("kucing")
h2 = Hewan("kelinci")

Hewan.jenis = "liar"

print(h1.nama, h1.jenis)
print(h2.nama, h2.jenis)
