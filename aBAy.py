class Product:
    def __init__(self, name,price):
        self.name = name
        self.price = price

#-----------------------------------------------

class Cart:
    def __init__(self, items):
        self.items = []
    def add(self,product):

        self.items.append(product)
        print("Добавить товар в корзину")

    def remove(self,product_name):
        for product in self.items:
            if product_name == product.name:
                self.items.remove(product)
        print("Удалить товар по названию")
    
    def get_total(self):
        total=0
        for product in self.items:
            total += product.price

    def clear(self):
        self.items=[]
        print("Очистить коризну")

#----------------------------------------------------

class Shop:
    def __init__(self):
        self.products={
            Product("Яблоко", 50),
            Product("Банан", 30),
            Product("Хлеб",40),
            Product("Молоко",60)
        }
    def show_products(self):
        print("Список товаров")
        for product in self.products:
        print(product)



#------------------------------------------

class User:
    def __init__(self, name,cart):
        self.name = name
        self.cart=cart
        self.history=[]
    def add_history(self,action):
        self.history.append(action)

#-----------------------------------
class StoreApp:
        def __init__(self, user):
            self.name = user
            self.shop =Shop()
           

        def start(self):
            print("Добро пожаловать, {self.user.name}!")

            while True:
                command = input("Введите команду: ")

                if command == "show":
                    print("Список товаров:")
                    for product in self.products:
                        print(product)
                    self.user.add_history("Просмотр списка товаров")

                elif command == "exit":
                    print("Выход из программы")

                else:
                    print("Неизвестная команда")