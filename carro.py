
class Carro:
    def __init__(self, marca, modelo, ano, cor, placa, valor_diaria):
        self.__marca = marca
        self.__modelo = modelo
        self.__ano = ano
        self.__cor = cor
        self.__placa = placa
        self.__valor_diaria = valor_diaria
        self.__disponivel = True

    @property
    def marca(self):
        return self.__marca

    @property
    def modelo(self):
        return self.__modelo

    @property
    def ano(self):
        return self.__ano

    @property
    def cor(self):
        return self.__cor

    @property
    def placa(self):
        return self.__placa

    @property
    def valor_diaria(self):
        return self.__valor_diaria

    @property
    def disponivel(self):
        return self.__disponivel

    @disponivel.setter
    def disponivel(self, estado):
        self.__disponivel = estado

    def exibir_dados(self):
        status = "Disponível" if self.__disponivel else "Alugado"

        return (
            f"{self.__marca} {self.__modelo} | "
            f"Ano: {self.__ano} | Cor: {self.__cor} | "
            f"Placa: {self.__placa} | "
            f"Diária: R$ {self.__valor_diaria:.2f} | "
            f"Status: {status}"
        )

    def para_dicionario(self):
        """Transforma o objeto Carro em um dicionário."""
        return {
            "marca": self.marca,
            "modelo": self.modelo,
            "ano": self.ano,
            "cor": self.cor,
            "placa": self.placa,
            "valor_diaria": self.valor_diaria,
            "disponivel": self.disponivel
        }

    @classmethod
    def de_dicionario(cls, dados):
        """Reconstrói um objeto Carro a partir de um dicionário."""
        carro = cls(
            dados["marca"],
            dados["modelo"],
            dados["ano"],
            dados["cor"],
            dados["placa"],
            dados["valor_diaria"]
        )

        carro.disponivel = dados["disponivel"]

        return carro
