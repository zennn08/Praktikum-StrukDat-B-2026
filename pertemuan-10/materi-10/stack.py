""""Stack adalah struktur data linear yang
mengikuti prinsip LIFO (Last In, First Out).

Artinya: Elemen yang terakhir kali
dimasukkan, akan menjadi elemen yang
pertama kali dikeluarkan.

Implementasi stack dapat menggunakan
array atau linked list

Implementasi dengan array, kemungkinan
stack dalam kondisi penuh 

Implementasi dengan linked list, stack tidak
pernah penuh
"""
class Stack:
    def __init__(self):
        self.stack = [] #menampung elemen/data
        