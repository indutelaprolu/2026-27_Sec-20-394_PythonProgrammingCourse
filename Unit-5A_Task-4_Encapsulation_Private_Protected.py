class Bank:
    def __init__(self):
        self._balance = 1000  # protected
        self.__pin = 1234    # private
    def show(self):
        print("Balance:", self._balance)
        print("PIN:", self.__pin)

b = Bank()
b.show()
print(b._balance)
print(b._pin)

