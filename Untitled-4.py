class DynamicStack:
    def __init__(self, capacity=4):
        self.stack = [None] * capacity
        self.capacity = capacity
        self.top = -1

    def is_empty(self):
        return self.top == -1

    def is_full(self):
        return self.top == self.capacity - 1

    # Fungsi untuk menggandakan kapasitas stack
    def resize(self):
        new_capacity = self.capacity * 2
        new_stack = [None] * new_capacity

        for i in range(self.capacity):
            new_stack[i] = self.stack[i]

        self.stack = new_stack
        self.capacity = new_capacity
        print(f"Kapasitas bertambah menjadi {self.capacity}")

    # Push elemen ke stack
    def push(self, item):
        if self.is_full():
            self.resize()

        self.top += 1
        self.stack[self.top] = item

    # Pop elemen dari stack
    def pop(self):
        if self.is_empty():
            print("Stack kosong!")
            return None

        item = self.stack[self.top]
        self.top -= 1
        return item

    # Melihat elemen paling atas
    def peek(self):
        if self.is_empty():
            print("Stack kosong!")
            return None
        return self.stack[self.top]

    def display(self):
        if self.is_empty():
            print("Stack kosong!")
        else:
            print("Isi stack:", self.stack[:self.top + 1])


# ==== Contoh Penggunaan ====
stack = DynamicStack()

stack.push(10)
stack.push(20)
stack.push(30)
stack.push(40)
stack.push(50)     # kapasitas akan otomatis bertambah

stack.display()

print("Elemen pop:", stack.pop())
stack.display()
