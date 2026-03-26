from conta_bancaria import ContaBancaria

def main():
    conta_andre = ContaBancaria("Andre", 1000.0)
    print(conta_andre)

    conta_andre.depositar(500.0)
    print("Após depósito de R$500.00:")
    print(conta_andre)

    conta_andre.sacar(200.0)
    print("Após saque de R$200.00:")
    print(conta_andre)

if __name__ == "__main__":
    main()