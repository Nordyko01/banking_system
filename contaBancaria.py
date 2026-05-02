class ContaBancaria:
    def __init__(self, titular, saldo):
        self.titular = titular
        self.saldo = saldo
        self.extrato = [] 
        self._registrar_extrato("Abertura de conta", saldo)

    def _registrar_extrato(self, tipo, valor):
        self.extrato.append(f"{tipo}: R$ {valor:.2f}")

    def __str__(self):
        return f"Titular: {self.titular} | Saldo Atual: R$ {self.saldo:.2f}"

    def __str__(self):
        return f"{self.__class__.__name__}: {', '.join([f'{chave}={valor}' for chave, valor in self.__dict__.items()])}"

class movimentacoesConta(ContaBancaria):
    def __init__(self, *args, **kw):
        super().__init__( *args, **kw)

    def depositar(self):
        try:
            deposito = float(input("Digite o valor a ser depositado: "))
            if deposito > 0:
                self.saldo += deposito
                self._registrar_extrato("Depósito", deposito)
                print("Depósito realizado com sucesso")
            else:
                print("Valor inválido")
                return
        except:
            print("O seu depósito não pode ser realizado.")

    def sacar(self):
        try:
            sacar = float(input("Digite o valor a ser sacado: "))
            if self.saldo >= sacar:
                self.saldo -= sacar
                self._registrar_extrato("Saque", sacar)
                print("Saque realizado com sucesso")
            else:
                print("Saldo insuficiente")
        except:
            print("O seu depósito não pode ser realizado.")



    def exibir_extrato(self):
        print(f"\n--- Extrato Bancário: {self.titular} ---")
        if not self.extrato:
            print("Nenhuma movimentação realizada.")
        else:
            for operacao in self.extrato:
                print(operacao)
        print(f"Saldo Final: R$ {self.saldo:.2f}")
        print("-" * 30)


conta = movimentacoesConta("Jorge C. Nunes", 0)

print(conta)
conta.depositar()
conta.sacar()
conta.exibir_extrato()