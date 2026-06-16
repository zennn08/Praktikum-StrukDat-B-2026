class Node:
    def __init__(self, nama, keluhan):
        self.nama=nama
        self.keluhan= keluhan
        self.next= None

class antrian:                        
    def __init__(self):
        self.head=None
        self.tail= None
        self._size=0
        self._nomor_antrian = 0

    def is_empty(self):                  
        return self._size == 0

    def size(self):
        return self._size

    def enqueue(self, nama, keluhan):
        node_baru = Node(nama, keluhan)
        self._nomor_antrian += 1

        if self.tail is None:
            self.head=node_baru
            self.tail=node_baru
        else:
            self.tail.next= node_baru
            self.tail= node_baru

        self._size += 1
        print(f"[daftar] {nama} terdaftar dengan keluhan: "
              f"{keluhan} (No. Antrian: {self._nomor_antrian})")

    def dequeue(self):
        if self.is_empty():
            print("antrian kosong, tidak ada pasien yang bisa dipanggil")
            return None

        pasien_dipanggil =self.head
        self.head = self.head.next

        if self.head is None:
            self.tail =None

        self._size -= 1
        print(f"dokter manggil: {pasien_dipanggil.nama} "
              f"(keluhan: {pasien_dipanggil.keluhan})")
        print()
        return pasien_dipanggil

    def peek(self):
        if self.is_empty():
            print("antrian kosong, tidak ada pasien")
            print()
            return None

        print(f"pasien berikutnya: {self.head.nama} "
              f"— {self.head.keluhan}")
        print()
        return self.head

    def clear(self):
        self.head=None
        self.tail=None
        self._size = 0
        print("[sesi poliklinik selesai]x antrian dibubarkan")
        print()

    def tampilkan_antrian(self):         
        print("[antrian sekarang]")
        if self.is_empty():
            print("(Antrian kosong)")
            return

        current=self.head
        urutan=1
        while current is not None:
            print(f"{urutan}. {current.nama} : {current.keluhan}")
            current = current.next
            urutan += 1
        print()

antrian = antrian()                  

#cek antrian
if antrian.is_empty():
    print("Apakah antrian kosong? ya, antrian masih kosong")
    print()
else:
    print("apakah antrian kosong? tidak, masih ada pasien")
    print()

#daftarin pasien ke antrian
antrian.enqueue("eeng", "sakit otak")
antrian.enqueue("faras", "sakit jiwa")
antrian.enqueue("faris", "sakit pura pura")

#jumlah pasien menunggu
print(f"jumlah pasien menunggu: {antrian.size()} orang")
print()

#nengok pasien yang mau dipanggil
antrian.peek()
#keluarkan pasien yang udah dipanggil
antrian.dequeue()
#pasien baru datang
antrian.enqueue("hakim", "nyeri otot")
#menengok seluruh antrian
antrian.tampilkan_antrian()
#keluarkan pasien yang baru dipanggil
antrian.dequeue()

#nengok jumlah pasien nunggu
print(f"jumlah pasien masih menunggu: {antrian.size()} orang")
print()

#sesi habis, antrian dikosongkan
antrian.clear()
