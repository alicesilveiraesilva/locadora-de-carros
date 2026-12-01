
from datetime import date, timedelta


class Locacao:
    MULTA_DIARIA = 50.00

    def __init__(self, cliente, carro, dias):
        if not carro.disponivel:
            raise ValueError("Este carro não está disponível.")

        if dias <= 0:
            raise ValueError("A locação deve ter pelo menos 1 dia.")

        self.__cliente = cliente
        self.__carro = carro
        self.__data_locacao = date.today()
        self.__dias = dias
        self.__data_prevista = self.__data_locacao + timedelta(days=dias)
        self.__status = "Ativa"
        self.__valor_total = None

        self.__carro.disponivel = False

    @property
    def cliente(self):
        return self.__cliente

    @property
    def carro(self):
        return self.__carro

    @property
    def data_locacao(self):
        return self.__data_locacao

    @property
    def data_prevista(self):
        return self.__data_prevista

    @property
    def dias(self):
        return self.__dias

    @property
    def status(self):
        return self.__status

    @property
    def valor_total(self):
        return self.__valor_total

    def calcular_valor(self):
        return round(self.__carro.valor_diaria * self.__dias, 2)

    def devolver_carro(self, data_devolucao=None):
        if self.__status == "Finalizada":
            raise ValueError("Esta locação já foi finalizada.")

        if data_devolucao is None:
            data_devolucao = date.today()

        if data_devolucao < self.__data_locacao:
            raise ValueError("A data de devolução é inválida.")

        atraso = max(
            0,
            (data_devolucao - self.__data_prevista).days
        )

        multa = atraso * self.MULTA_DIARIA
        valor_aluguel = self.calcular_valor()

        self.__valor_total = round(valor_aluguel + multa, 2)
        self.__status = "Finalizada"
        self.__carro.disponivel = True

        return {
            "dias_atraso": atraso,
            "valor_aluguel": valor_aluguel,
            "multa": multa,
            "valor_total": self.__valor_total
        }

    def exibir_dados(self):
        return (
            f"Cliente: {self.__cliente.nome} | "
            f"Carro: {self.__carro.marca} {self.__carro.modelo} | "
            f"Data da locação: {self.__data_locacao} | "
            f"Previsão de devolução: {self.__data_prevista} | "
            f"Período: {self.__dias} dias | "
            f"Status: {self.__status}"
        )

    def para_dicionario(self):
        """Transforma a locação em um dicionário para o JSON."""
        return {
            "cliente_cpf": self.__cliente.cpf,
            "carro_placa": self.__carro.placa,
            "data_locacao": self.__data_locacao.isoformat(),
            "dias": self.__dias,
            "data_prevista": self.__data_prevista.isoformat(),
            "status": self.__status,
            "valor_total": self.__valor_total
        }

    @classmethod
    def de_dicionario(cls, dados, cliente, carro):
        """Reconstrói uma locação usando os objetos Cliente e Carro."""

        locacao = cls.__new__(cls)

        locacao.__cliente = cliente
        locacao.__carro = carro
        locacao.__data_locacao = date.fromisoformat(
            dados["data_locacao"]
        )
        locacao.__dias = dados["dias"]
        locacao.__data_prevista = date.fromisoformat(
            dados["data_prevista"]
        )
        locacao.__status = dados["status"]
        locacao.__valor_total = dados["valor_total"]

        # Mantém o carro indisponível se a locação estiver ativa
        if locacao.__status == "Ativa":
            carro.disponivel = False

        return locacao
