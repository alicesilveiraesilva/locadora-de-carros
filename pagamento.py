
from datetime import date


class Pagamento:

    def __init__(
        self,
        locacao,
        valor_aluguel,
        multa,
        comissao,
        data_pagamento=None
    ):
        self.__locacao = locacao
        self.__valor_aluguel = valor_aluguel
        self.__multa = multa
        self.__comissao = comissao
        self.__valor_total = round(valor_aluguel + multa, 2)
        self.__data_pagamento = data_pagamento or date.today()

    @property
    def locacao(self):
        return self.__locacao

    @property
    def valor_aluguel(self):
        return self.__valor_aluguel

    @property
    def multa(self):
        return self.__multa

    @property
    def comissao(self):
        return self.__comissao

    @property
    def valor_total(self):
        return self.__valor_total

    @property
    def data_pagamento(self):
        return self.__data_pagamento

    def exibir_dados(self):
        return (
            f"Cliente: {self.__locacao.cliente.nome} | "
            f"Aluguel: R$ {self.__valor_aluguel:.2f} | "
            f"Multa: R$ {self.__multa:.2f} | "
            f"Total: R$ {self.__valor_total:.2f} | "
            f"Comissão: R$ {self.__comissao:.2f} | "
            f"Data: {self.__data_pagamento}"
        )

    def para_dicionario(self):
        return {
            "cliente_cpf": self.__locacao.cliente.cpf,
            "carro_placa": self.__locacao.carro.placa,
            "funcionario_cpf": (
                self.__locacao.funcionario.cpf
                if self.__locacao.funcionario
                else None
            ),
            "valor_aluguel": self.__valor_aluguel,
            "multa": self.__multa,
            "comissao": self.__comissao,
            "valor_total": self.__valor_total,
            "data_pagamento": self.__data_pagamento.isoformat()
        }
