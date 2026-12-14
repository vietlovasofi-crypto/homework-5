class device:
    def __init__(self, brand="asus"):
        self.brand = brand


class laptop(device):
    def __init__(self, brand="asus", ram="16gb"):
        super().__init__(brand)
        self.ram = ram


class gaming_laptop(laptop):
    def __init__(self, brand="asus", ram="16gb", gpu="rtx 4060"):
        super().__init__(brand, ram)
        self.gpu = gpu


class pro_gaming_laptop(gaming_laptop):
    def __init__(self, brand="asus", ram="16gb", gpu="rtx 4060", screen="144hz"):
        super().__init__(brand, ram, gpu)
        self.screen = screen


my_pc = pro_gaming_laptop("lenovo", "32gb", "rtx 4070", "165hz")

print("бренд:", my_pc.brand)
print("память:", my_pc.ram)
print("видеокарта:", my_pc.gpu)
print("экран:", my_pc.screen)
