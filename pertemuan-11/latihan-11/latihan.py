class Node:
  def __init__(self, nama, keluhan):
    self.nama = nama
    self.keluhan = keluhan
    self.next = None

class Queue:
  def __init__(self):
    self.head = None
    self.tail = None
    self.banyak = 0

  def enqueue(self, nama, keluhan):
    node_baru = Node(nama, keluhan)
    if self.tail is None:
      self.head = self.tail = node_baru
      self.banyak += 1
      return
    
    self.tail.next = node_baru
    self.tail = node_baru
    self.banyak += 1

  def dequeue(self):
    if self.isEmpty():
      return "Queue is empty"
    temp = self.head
    self.head = temp.next
    self.banyak -= 1
    if self.head is None:
      self.tail = None
    return temp.nama

  def peek(self):
    if self.isEmpty():
      return "Queue is empty"
    return self.head.nama

  def isEmpty(self):
    return self.banyak == 0

  def banyak_pasien(self):
    return self.banyak
  
  def kosongkan_antrian(self):
    self.head = None
    self.tail = None
    self.banyak = 0

  def printQueue(self):
    temp = self.head
    no = 1
    print()
    print('[ANTRIAN SAAT INI]')
    while temp:
      print(f"{temp.nama} -> {temp.keluhan} (No. Antrian: {no})", end='\n')
      temp = temp.next
      no +=1
    print()

print('====================================')
print('SISTEM ANTRIAN POLI UMUM RS Sehat Bersama')
print('====================================')


pasien = Queue()

print("Apakah antrian kosong?", pasien.isEmpty())
print()

pasien.enqueue('Budi', 'demam tinggi')
pasien.enqueue('Ani', 'batuk pilek')
pasien.enqueue('Citra', 'sakit kepala')

pasien.printQueue()

print("Apakah antrian kosong?", pasien.isEmpty())


print('Jumlah pasien menunggu: ', pasien.banyak)
print('Pasien berikutnya:', pasien.peek())
print('Dokter memanggil:', pasien.dequeue())

pasien.enqueue('Dodi', 'nyeri perut')
pasien.printQueue()

print('Dokter memanggil:', pasien.dequeue())
print('Jumlah pasien menunggu: ', pasien.banyak)

print('sesi poliklinik selesai. antrian dikosongkan')
pasien.kosongkan_antrian()
