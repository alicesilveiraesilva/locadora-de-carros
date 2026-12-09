
from pessoa import Pessoa


class Funcionario(Pessoa):

    PERCENTUAL_COMISSAO = 0.05

    def __init__(self, nome, cpf, matricula, cargo):
        super().__init__(nome, cpf)
        self.__matricula = matricula
        self.__cargo = cargo

    @property
    def matricula(self):
        return self.__matricula

    @property
    def cargo(self):
        return self.__cargo

    def calcular_comissao(self, valor_aluguel):
        return round(
            valor_aluguel * self.PERCENTUAL_COMISSAO, 2
        )

    def exibir_dados(self):
        return (
            f"FUNCIONÁRIO: {self.nome} | "
            f"CPF: {self.cpf} | "
            f"Matrícula: {self.__matricula} | "
            f"Cargo: {self.__cargo}"
        )

    def para_dicionario(self):
        return {
            "nome": self.nome,
            "cpf": self.cpf,
            "matricula": self.matricula,
            "cargo": self.cargo
        }

    @classmethod
    def de_dicionario(cls, dados):
        return cls(
            dados["nome"],
            dados["cpf"],
            dados["matricula"],
            dados["cargo"]
        )
