class Bank :
    __accno = 0 #private Variable done by ' __ '
    __name = 0
    __balance = 0

    def __init__(self,accno,name,bal):
        self.__accno = accno
        self.__name = name
        self.__balance = bal


    def getaccno(self):
        return self.__accno
    
    def setaccno(self,accno):
        self.__accno = accno

    def getname(self):
        return self.__name
    
    def setname(self,name):
        self.__name = name

    def getbalance(self):
        return self.__balance
        
    def setbalance(self,balance):
        self.__balance = balance

b = Bank(55661,'Hiten',566660)
# print(b.__accno)
# print(b.getaccno())
# b.setaccno(333)
# print(b.getaccno())


# Name Mangling
print(b._Bank__accno)