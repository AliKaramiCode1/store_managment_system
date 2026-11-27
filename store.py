from product import Product
import json
from exceptions import DuplicateProductError , ProductNotFoundError , InvalidFileError

class Store():
    def __init__(self):
        self.products = []
        
    def add_product(self , product):
        for i in self.products:
            if i.id == product.id:
                raise DuplicateProductError(f"product with ID {product.id} already exists")
        self.products.append(product)
        return "product added successfully."

    def remove_product(self , product_id = None , product_name = None):
        for i in self.products:
            if i.id == product_id or i.name == product_name:
                self.products.remove(i)
                return "product removed successfully."
                
            
        raise ProductNotFoundError("product was not found")
                
    def search_product(self , product_id = None , product_name = None):
        for i in self.products:
            if i.id == product_id or i.name == product_name:
                return i
        raise ProductNotFoundError("product was not found")
            
    def buy_product(self , quantity , product_id = None , product_name = None):
        for i in self.products:
            if i.id == product_id or i.name == product_name:
                return i.buy(quantity)
        raise ProductNotFoundError("product was not found")
                
    def show_products(self):
        if len(self.products) == 0:
            return " No products avaible "
        else:
            for product in self.products:  
                print(product)
                
    def save(self):
        data = []
        for i in self.products:
            data.append(i.to_dict())
        with open("products.json" , "w") as file:
            json.dump(data , file , indent = 4)
        return "file saved."
    def load(self):
        with open("products.json" , "r") as file:
            try:
                data = json.load(file)
                self.products = []
                for i in data:
                    product = Product(
                        i["id"] ,
                        i["product_name"] , 
                        i["product_price"] ,
                        i["product_stock"])
                    self.products.append(product)
            except (FileNotFoundError , json.JSONDecodeError):
                self.products = []
                raise InvalidFileError("invalid or missing products file")
        
        
        
        
        
        
        
        
        
        
    
    