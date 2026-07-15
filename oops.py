class ticket:
    Source="Hyd"
    Destination="Goa"
    total=0
    def __init__(self,name,age,gmail,phone):
        self.name=name
        self.age=age
        self.gmail=gmail
        self.phone=phone
        ticket.total+=1
t1=ticket("siva reddy","20","bulletsivareddy37@gmail.com","9059322040")
print(t1)
print(t1.name)
print(t1.age)
print(t1.gmail)
print(t1.phone)
