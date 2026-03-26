class ContaBancaria:
    titular: str
    __saldo: float

    def __init__(self, titular: str, saldo_inicial: float = 0.0):
        self.titular = titular
        self.__saldo = saldo_inicial

    def get_saldo(self) -> float:
        return self.__saldo
    
    def depositar(self, valor: float) -> None:
        if valor > 0:
            self.__saldo += valor
        else:
            print("Valor de depósito deve ser positivo.")

    def sacar(self, valor: float) -> None:
        if valor > self.__saldo:
            print("Saldo insuficiente para saque.")
        elif valor <= 0:
            print("Valor de saque deve ser positivo.")
        else:
            self.__saldo -= valor

    def __str__(self) -> str:
        return f"Conta do titular: {self.titular}, Saldo: R${self.__saldo:.2f}"