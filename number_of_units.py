class Shop:
    def __init__(self, shop_name, store_type):
        self.shop_name = shop_name
        self.store_type = store_type
        self.number_of_units = 0

    def describe_shop(self):
        print(f"Магазин: {self.shop_name} | Категорія: {self.store_type}")

    def open_shop(self):
        print(f"Онлайн-магазин '{self.shop_name}' успішно запущено!")