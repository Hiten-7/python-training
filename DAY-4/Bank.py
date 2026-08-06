class bank :
    accno = 599800
    name ="Hiten Hemanani"

    def __init__(self,accno,name) :
        self.accno = accno
        self.name = name

    def show(self) :
        print("Account Number : ",self.accno)
        print("Name : ",self.name)
b = bank(599800,"Hiten Hemanani")
b2 = bank(566880,"Jhon Snow")
# print(b.name)
b.show()
b2.show()

print(b.name)

