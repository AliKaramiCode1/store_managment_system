from product import Product
from store import Store
from exceptions import InvalidMenuChoiceError , ProductNotFoundError , DuplicateProductError , OutOfStockError

store = Store()
while True:
    print(
        "______STORE MENU______ \n " ,
        "1.Add product \n" ,
        " 2.Remove product \n" ,
        " 3.Search product \n" ,
        " 4.Buy product \n" ,
        " 5.Show products \n" ,
        " 6.save \n" , 
        " 7.load \n" , 
        " 0.Exit"
        )
    try:
        inp = int(input("Enter menu you want:"))
        if inp < 0 or inp > 7:
            raise InvalidMenuChoiceError()
    except ValueError:
        print("please enter a number")
    except InvalidMenuChoiceError:
        print("Invalid choice")

    if inp == 1:
        try:
            #the ID can also be a string
            id = int(input("Enter the product ID:"))
            name = str(input("Enter the product name:"))
            price = float(input("Enter the product price:"))
            stock = int(input("Enter the product stock:"))
            product = Product(id, name, price, stock)
            print(store.add_product(product))
        except DuplicateProductError as e:
            print(e)
        except ValueError:
            print("please enter valid values")
    elif inp == 2:
        print("1.search by ID" ,
              "2.search by name"
            )
        choice = int(input("select the search method:"))
        try:
            if choice == 1:
                product_id = int(input("Enter the ID of the product you want to delete:"))
                print(store.remove_product(product_id=product_id))
            elif choice == 2:
                product_name = str(input("Enter the name of the product you want to delete:"))
                print(store.remove_product(product_name=product_name))
        except ProductNotFoundError as e:
            print(e)
            
    elif inp == 3:
        print("1.search by ID" ,
              "2.search by name"
            )
        choice = int(input("select the search method:"))
        try:
            if choice == 1:
                product_id = int(input("Enter the ID of the product you want to search for:"))
                print(store.search_product(product_id=product_id))
            elif choice == 2:
                product_name = str(input("Enter the name of the product you want to search for:"))
                print(store.search_product(product_name=product_name))
        except ProductNotFoundError as e:
            print(e)
            
    elif inp == 4:
        print("1.search by ID" ,
              "2.search by name"
            )
        choice = int(input("select the search method:"))
        quantity = int(input("Enter the product quantity:"))
        try:
            if choice == 1:
                product_id = int(input("Enter the ID of the product you want to buy:"))
                print(store.buy_product(product_id=product_id , quantity=quantity))
            elif choice == 2:
                product_name = str(input("Enter the name of the product you want to buy:"))
                print(store.buy_product(product_name=product_name , quantity=quantity))
        except ProductNotFoundError as e:
            print(e)
        except OutOfStockError as e:
            print(e)
    elif inp == 5:
        print(store.show_products())
    elif inp == 6:
        print(store.save())
    elif inp == 7:
        print(store.load())
    elif inp == 0:
        print("GOODBYE")
        break
    
    
#EXAMPLE FOR UPDATE_PRICE AND ADD_STOCK METHOD
#product = Product(1, "book", 120 , 5)
#product.update_price(140)
#product.add_stock(5)
#print(product)
        
        
