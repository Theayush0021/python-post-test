from abc import ABC , abstractmethod

class Payment(ABC):
    @abstractmethod
    def pay(self):
        pass
    def recipt(self):
        pass

class Gpay(Payment):
    def pay(self):
        print("Payment done throw Gpay")

    def recipt(self):
        print("receipt generated throw Gpay ")

class CreditCard(Payment):
    def pay(self):
        print("Payment done throw Credit Card")

    def recipt(self):
        print("Recipt generated throw cradit card")

g=Gpay()
cc=CreditCard()

print("Gpay:")
g.pay()
g.recipt()

print("Credit Card:")
cc.pay()
cc.recipt()


