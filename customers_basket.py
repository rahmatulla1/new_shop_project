import json
FILE_PRODUCT = "products.json"
FILE_CUSTOMER = "customers_basket.json"
FILE_FAVORITE_CUSTOMER = "customer_favorite.json"
class Customer:
    def __init__(self,customer_name:str,today:str):
        self.name = customer_name
        with open(FILE_PRODUCT,'r',encoding="UTF-8")as file:
            self.products = json.load(file)
        with open(FILE_CUSTOMER,"r",encoding="UTF-8")as file:
            self.cusrmers = json.load(file)
    def add_basket(self):
        while True:
            product_name = input("Nomi :").lower().strip()
            product_quantity = int(input("KG :"))
            if product_name in self.products.keys() and self.products[product_name]["quantity"]>=product_quantity:
                if self.name in self.cusrmers.keys():
                    if product_name in self.cusrmers[self.name].keys():
                        self.cusrmers[self.name][product_name]["quantity"]+=product_quantity
                        self.cusrmers[self.name][product_name]["total"]+=product_quantity*self.products[product_name]["price"]
                    else:
                        self.cusrmers[self.name][product_name] = {"quantity":product_quantity,"total":product_quantity*self.products[product_name]["price"]}
                else  :
                    self.cusrmers[self.name] = {product_name :{"quantity":product_quantity,"total":product_quantity*self.products[product_name]["price"]}}
                with open(FILE_CUSTOMER,'w')as file:
                    json.dump(self.cusrmers,file,indent=4)
                break
            else:
                if self.products[product_name]["quantity"]<product_quantity:
                    print(f"bizda bu mahsulotda {self.products[product_name]["quantity"]} shuncha qolgan")
                else:
                    print("bizda bunday mahsulot yoq\nILtimos qayta kiriting")
                

class Basket(Customer):
    def __init__(self, customer_name, today):
        super().__init__(customer_name, today)
        with open(FILE_FAVORITE_CUSTOMER,'r')as file: 
            self.favorite_customer = json.load(file)

    def basket_menu(self):
        while True:
            print("1.Savatni ko'rish")
            print("2.Savatdan O'chirsh")
            print("0.Sotib olish")
            user_want= input(">> ")
            if user_want == '1':
                self.show_basket()
            elif user_want == '2':
                self.remove_in_basket()
            elif user_want == "0":
                self.buy_products()
                return
            else:
                return


    def remove_in_basket(self):
        user_liked_product = input("mahsulot nomi :").lower().strip()
        products_like = 1
        if self.name in self.cusrmers.keys():
            if user_liked_product in self.cusrmers[self.name]:
                self.cusrmers[self.name].pop(user_liked_product)
                with open(FILE_FAVORITE_CUSTOMER,"w")as file:
                    json.dump(self.cusrmers,file,indent=4)
            else:
                print("Bunda mahsulot savatda yo'q")
                products_like = 0
        else:
            print("Sizning savatingiz bo'sh ")
        self.products[user_liked_product]["Like"]-=products_like
        with open(FILE_PRODUCT,"w")as file:  
            json.dump(self.products,file,indent=4)


    def buy_products(self):
        summa = 0      
        for products in self.cusrmers[self.name].items():
            summa+=products[1]["total"]
        if self.name in self.cusrmers.keys():
            print(f"summa : {summa} To'landi !!")        
            print("XARIDINGIZ UCHUN RAHMAT") 
            self.cusrmers.pop(self.name)
            with open(FILE_CUSTOMER,'w')as file:
                json.dump(self.cusrmers,file,indent=4)
            


    def show_basket(self):
        summa = 0
        print(f"Xurmatli {self.name} sizning savatingda :")
        for products in self.cusrmers[self.name].items():
            print(f"{products[0]} > Kg :{products[1]["quantity"]}")
            summa+=products[1]["total"]
        print(f"Umumiy :{summa:,} so'm")            
