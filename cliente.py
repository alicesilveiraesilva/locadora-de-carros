
from pessoa import Pessoa


class Cliente(Pessoa):
    def __init__(self, nome, cpf, telefone, email):
        super().__init__(nome, cpf)
        self.__telefone = telefone
        self.__email = email

    @property
    def telefone(self):
        return self.__telefone

    @property
    def email(self):
        return self.__email

    def exibir_dados(self):
        return (
            f"CLIENTE: {self.nome} | CPF: {self.cpf} | "
            f"Telefone: {self.__telefone} | Email: {self.__email}"
        )

    def para_dicionario(self):
        """Transforma o objeto Cliente em um dicionário."""
        return {
            "nome": self.nome,
            "cpf": self.cpf,
            "telefone": self.telefone,
            "email": self.email
        }

    @classmethod
    def de_dicionario(cls, dados):
        """Reconstrói um objeto Cliente a partir de um dicionário."""
        return cls(
            dados["nome"],
            dados["cpf"],
            dados["telefone"],
            dados["email"]
        )

