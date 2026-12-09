class LocadoraError(Exception):
    """Exceção base do sistema de locadora."""
    pass


class CarroIndisponivelError(LocadoraError):
    """Erro quando tentam alugar um carro indisponível."""
    pass


class LocacaoInvalidaError(LocadoraError):
    """Erro quando os dados da locação são inválidos."""
    pass