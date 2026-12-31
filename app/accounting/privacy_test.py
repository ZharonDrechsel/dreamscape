class MyClass:
    def __init__(self, name, age, account_number):
        self.name = name
        self._age = age
        self.__account_number = account_number

    def __str__(self):
        print (f"Name:  {self.name}, Age:  {self._age}, account number:  {self.__account_number}")

class OtherClass(MyClass):
    def __init__(self, name, age, account_number, origin):
        super().__init__(name, age, account_number)
        self.origin = origin


        

data = MyClass('Zharon', 46, 12345)
print(data.name)
print(data._age)
print(data._MyClass__account_number)
test_class = OtherClass('Zharon', 46, 123, 'Norway')
this = test_class.name
print(this)
print(test_class._MyClass__account_number)


class Account:
    def __init__(self, name, balance, number):
        self.account_name = name
        self.account_balance = balance
        self.account_number = number
    
    def __str__(self):
        return f"{self.account_name}:   {self.account_balance}"
    

class Assets(Account):
    def __init__(self, name, balance, number):
        super().__init__(name, balance, number)
        self.cash = 0
        self.checking = 0
        self.savings = 0
        self.__name = name
        self.__balance = balance
        self.__number = number

    