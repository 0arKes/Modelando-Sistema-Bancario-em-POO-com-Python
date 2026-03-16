from abc import ABC, abstractmethod


class Historico:
    def __init__(self):
        self.transacoes = []

    def adicionar_transacao(self, transacao):
        self.transacoes.append(transacao)


class Conta:
    def __init__(self, saldo, numero, agencia, cliente):
        self.__saldo = saldo
        self.__numero = numero
        self.__agencia = agencia
        self.__cliente = cliente
        self.historico = Historico()

    @property
    def saldo(self):
        return self.__saldo

    @saldo.setter
    def saldo(self, valor):
        self.__saldo = valor

    @classmethod
    def nova_conta(cls, cliente, numero):
        return cls(0, numero, 0, cliente)

    def depositar(self, valor):
        if valor > 0:
            self.__saldo += valor
            print("Depósito realizado!")
            return True

        print("Operação inválida")
        return False

    def sacar(self, valor):
        if valor <= 0 or valor > self.__saldo:
            print("Operação inválida")
            return False

        self.__saldo -= valor
        print("Saque realizado!")
        return True


class ContaCorrente(Conta):
    def __init__(self, saldo, numero, agencia, cliente, limite=500, limite_saques=3):
        self.limite = limite
        self.limite_saques = limite_saques
        super().__init__(saldo, numero, agencia, cliente)

    def sacar(self, valor):

        if valor > self.limite:
            print("Valor excede o limite de saque")
            return False

        if self.limite_saques <= 0:
            print("Limite de saques atingido")
            return False

        sucesso = super().sacar(valor)

        if sucesso:
            self.limite_saques -= 1

        return sucesso


class Transacao(ABC):

    @abstractmethod
    def registrar(self, conta):
        pass


class Depositar(Transacao):
    def __init__(self, valor):
        self.valor = valor

    def registrar(self, conta):
        if conta.depositar(self.valor):
            conta.historico.adicionar_transacao(self)


class Sacar(Transacao):
    def __init__(self, valor):
        self.valor = valor

    def registrar(self, conta):
        if conta.sacar(self.valor):
            conta.historico.adicionar_transacao(self)


class Cliente:
    def __init__(self, endereco):
        self.endereco = endereco
        self.contas = []

    def realizar_transacao(self, conta, transacao: Transacao):
        transacao.registrar(conta)

    def adicionar_conta(self, conta):
        self.contas.append(conta)


class PessoaFisica(Cliente):
    def __init__(self, endereco, nome, cpf, data_nascimento):
        self.nome = nome
        self.cpf = cpf
        self.data_nascimento = data_nascimento
        super().__init__(endereco)




usuario1 = PessoaFisica("Rua1", "Jorge", 123, "01-01-2000")

conta1 = ContaCorrente.nova_conta(usuario1, 123)

usuario1.adicionar_conta(conta1)

deposito = Depositar(100)
usuario1.realizar_transacao(conta1, deposito)

saque = Sacar(50)
usuario1.realizar_transacao(conta1, saque)

print("Saldo atual:", conta1.saldo)

print("Transações registradas:", len(conta1.historico.transacoes))
