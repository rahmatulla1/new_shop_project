from customers_basket import *
def menu():

    user_name = input("Ismingiz :").capitalize().strip()
    date = input("sana :")
    while True:
        print("Grand super marketiga xush kelibsiz")
        print("1.sotib olish uchun savatga solish")
        print("2.savatga kirish")
        print("3.Sevimlilar")
        print("4.Til(eng)")
        print("0.Chiqsh")
        user_move = input(">> ")
        customer = Basket(user_name,date)
        if user_move == "1":
            customer.add_basket()
        elif user_move == "2":
            customer.basket_menu()
        elif user_move == "3":
            pass
        elif user_move == "4":
            pass
        elif user_move == "0":
            exit()
        elif user_move == "men mengerman":
            pass     
        else:
            print("iLTIMOS tOg'RI KiRiTinG")
menu()