from exceptions import OutOfStockError , NegativeValueError
class Product():
    def __init__(self , id , name , price , stock):
        self.id = id
        self.name = name
        self.price = price
        self.stock = stock
        
    def buy(self , quantity):
        if quantity <= 0:
            raise NegativeValueError("quantity must be greater than zero(0).")
            
        elif quantity > self.stock:
            raise OutOfStockError(f"not enough stock for {self.name}.")
            
        else:
            self.stock = self.stock - quantity
            return f"{quantity} units of the {self.name} product were purchased."
        
    def add_stock(self , quantity):
        if quantity <= 0:
            raise NegativeValueError("quantity must be a positive number.")
        self.stock = self.stock + quantity
        return f"{quantity} units of the {self.name} product were added to the warehouse."
            
    def update_price(self , price):
        if price <= 0:
            raise NegativeValueError("quantity must be a positive number.")
        self.price = price
        return f"the price of {self.name} was updated successfully"
        
    def to_dict(self):
        return {
            "id" : self.id ,
            "product_name" : self.name ,
            "product_price" : self.price ,
            "product_stock" : self.stock}
    
    def __str__(self):
        return f"product id is: {self.id} \n product name is: {self.name} \n product price is: {self.price} \n product stock is:{self.stock}"
            
    
