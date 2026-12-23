class ProductStore:
    total_product=0
    def __init__(self,name,price):
        self.name=name
        self.price=price
        ProductStore.total_product+=1



    @staticmethod
    def discounted_price(price,percentage):
        discounted_pr = price-(price)*percentage/100
        print(f"discount is : {discounted_pr}")

p1 = ProductStore("Mobile", 20000)
p2 = ProductStore("Laptop", 50000)
p3 = ProductStore("Headphones", 2000)

print("Total Products:", ProductStore.total_product)

ProductStore.discounted_price(p1.price,10)
ProductStore.discounted_price(p2.price,50)
ProductStore.discounted_price(p3.price,20)



