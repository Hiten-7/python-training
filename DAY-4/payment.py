from abc import ABC,abstractmethod

class payment(ABC):
    @abstractmethod
    def pay(self):
        pass
class UPI(payment):
    def pay(self):
        print("payment done by UPI")
class CC(payment):
    def pay(self):
        print("payment done by Credit card")
class DC(payment):
    def pay(self):
        print("Payment done by debit card")

if __name__ == "__main__":
    u = UPI()
    u.pay()