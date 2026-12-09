
from abc import ABC, abstractmethod


class Pessoa(ABC):

    def __init__(self, nome, cpf):
        self.__nome = nome
        self.__cpf = cpf

    @property
    def nome(self):
        return self.__nome

    @nome.setter
    def nome(self, novo_nome):
        if not novo_nome.strip():
            raise ValueError("O nome não pode ficar vazio.")

        self.__nome = novo_nome.strip()

    @property
    def cpf(self):
        return self.__cpf

    @abstractmethod
    def exibir_dados(self):
        pass
