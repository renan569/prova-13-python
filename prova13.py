class ContaBancaria:
    def __init__(self, titular, saldo_inicial=0):
        self._titular = titular      # atributo privado
        self._saldo = saldo_inicial  # atributo privado

    def depositar(self, valor):
        if valor > 0:
            self._saldo += valor
            print(f"Depósito de R${valor:.2f} realizado com sucesso.")
        else:
            print("Valor de depósito inválido.")

    def sacar(self, valor):
        if valor > 0:
            if self._saldo >= valor:
                self._saldo -= valor
                print(f"Saque de R${valor:.2f} realizado com sucesso.")
            else:
                print("Saldo insuficiente para saque.")
        else:
            print("Valor de saque inválido.")

    def exibir_saldo(self):
        print(f"Titular: {self._titular} | Saldo atual: R${self._saldo:.2f}")
        
# Criando uma conta bancária
conta = ContaBancaria("Renan", 1000)

conta.exibir_saldo()   # Mostra saldo inicial
conta.depositar(500)   # Faz um depósito
conta.sacar(300)       # Faz um saque
conta.sacar(2000)      # Tentativa de saque maior que o saldo
conta.exibir_saldo()   # Mostra saldo atualizado


