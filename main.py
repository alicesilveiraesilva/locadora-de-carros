
from datetime import date, datetime

from cliente import Cliente
from funcionario import Funcionario
from carro import Carro
from locacao import Locacao
from pagamento import Pagamento
from armazenamento import salvar_dados, carregar_dados
from excecoes import LocadoraError


# Listas que armazenam os objetos durante a execução
clientes = []
funcionarios = []
carros = []
locacoes = []
pagamentos = []


def carregar_cadastros():
    """Carrega os registros dos arquivos JSON."""

    dados_clientes = carregar_dados("clientes.json")
    dados_funcionarios = carregar_dados("funcionarios.json")
    dados_carros = carregar_dados("carros.json")
    dados_locacoes = carregar_dados("locacoes.json")
    dados_pagamentos = carregar_dados("pagamentos.json")

    clientes.clear()
    funcionarios.clear()
    carros.clear()
    locacoes.clear()
    pagamentos.clear()

    for dados in dados_clientes:
        clientes.append(Cliente.de_dicionario(dados))

    for dados in dados_funcionarios:
        funcionarios.append(Funcionario.de_dicionario(dados))

    for dados in dados_carros:
        carros.append(Carro.de_dicionario(dados))

    # Reconstrói os relacionamentos das locações
    for dados in dados_locacoes:
        cliente = next(
            (c for c in clientes if c.cpf == dados["cliente_cpf"]),
            None
        )

        carro = next(
            (c for c in carros if c.placa == dados["carro_placa"]),
            None
        )

        cpf_funcionario = dados.get("funcionario_cpf")

        funcionario = next(
            (f for f in funcionarios if f.cpf == cpf_funcionario),
            None
        )

        if cliente is None or carro is None:
            print("Aviso: locação com cliente ou carro não encontrado.")
            continue

        locacao = Locacao.de_dicionario(
            dados, cliente, carro, funcionario
        )

        locacoes.append(locacao)

    # O histórico de pagamentos é carregado como dicionários
    pagamentos.extend(dados_pagamentos)


def salvar_clientes():
    salvar_dados(
        "clientes.json",
        [cliente.para_dicionario() for cliente in clientes]
    )


def salvar_funcionarios():
    salvar_dados(
        "funcionarios.json",
        [funcionario.para_dicionario() for funcionario in funcionarios]
    )


def salvar_carros():
    salvar_dados(
        "carros.json",
        [carro.para_dicionario() for carro in carros]
    )


def salvar_locacoes():
    salvar_dados(
        "locacoes.json",
        [locacao.para_dicionario() for locacao in locacoes]
    )


def salvar_pagamentos():
    salvar_dados("pagamentos.json", pagamentos)


def cadastrar_cliente():
    print("\n--- CADASTRO DE CLIENTE ---")

    nome = input("Nome: ").strip()
    cpf = input("CPF: ").strip()
    telefone = input("Telefone: ").strip()
    email = input("E-mail: ").strip()

    if not nome or not cpf or not telefone or not email:
        print("Todos os campos são obrigatórios.")
        return

    if any(cliente.cpf == cpf for cliente in clientes):
        print("Já existe um cliente cadastrado com esse CPF.")
        return

    cliente = Cliente(nome, cpf, telefone, email)
    clientes.append(cliente)

    salvar_clientes()
    print("Cliente cadastrado com sucesso!")


def listar_clientes():
    print("\n--- CLIENTES CADASTRADOS ---")

    if not clientes:
        print("Nenhum cliente cadastrado.")
        return

    for cliente in clientes:
        print(cliente.exibir_dados())


def cadastrar_funcionario():
    print("\n--- CADASTRO DE FUNCIONÁRIO ---")

    nome = input("Nome: ").strip()
    cpf = input("CPF: ").strip()
    matricula = input("Matrícula: ").strip()
    cargo = input("Cargo: ").strip()

    if not nome or not cpf or not matricula or not cargo:
        print("Todos os campos são obrigatórios.")
        return

    if any(f.cpf == cpf for f in funcionarios):
        print("Já existe um funcionário com esse CPF.")
        return

    if any(f.matricula == matricula for f in funcionarios):
        print("Essa matrícula já está cadastrada.")
        return

    funcionario = Funcionario(nome, cpf, matricula, cargo)
    funcionarios.append(funcionario)

    salvar_funcionarios()
    print("Funcionário cadastrado com sucesso!")


def listar_funcionarios():
    print("\n--- FUNCIONÁRIOS CADASTRADOS ---")

    if not funcionarios:
        print("Nenhum funcionário cadastrado.")
        return

    for funcionario in funcionarios:
        print(funcionario.exibir_dados())


def cadastrar_carro():
    print("\n--- CADASTRO DE CARRO ---")

    marca = input("Marca: ").strip()
    modelo = input("Modelo: ").strip()
    cor = input("Cor: ").strip()
    placa = input("Placa: ").strip()

    if not marca or not modelo or not cor or not placa:
        print("Todos os campos são obrigatórios.")
        return

    if any(carro.placa == placa for carro in carros):
        print("Já existe um carro cadastrado com essa placa.")
        return

    ano = int(input("Ano: "))
    valor_diaria = float(input("Valor da diária: R$ "))

    if ano <= 0 or valor_diaria <= 0:
        print("Ano e valor da diária devem ser positivos.")
        return

    carro = Carro(marca, modelo, ano, cor, placa, valor_diaria)

    carros.append(carro)
    salvar_carros()

    print("Carro cadastrado com sucesso!")


def listar_carros():
    print("\n--- CARROS CADASTRADOS ---")

    if not carros:
        print("Nenhum carro cadastrado.")
        return

    for carro in carros:
        print(carro.exibir_dados())


def realizar_locacao():
    print("\n--- REALIZAR LOCAÇÃO ---")

    if not clientes:
        print("Cadastre pelo menos um cliente primeiro.")
        return

    if not funcionarios:
        print("Cadastre pelo menos um funcionário primeiro.")
        return

    if not any(carro.disponivel for carro in carros):
        print("Não existem carros disponíveis.")
        return

    print("\nClientes cadastrados:")
    listar_clientes()

    cpf = input("\nDigite o CPF do cliente: ").strip()

    cliente = next(
        (c for c in clientes if c.cpf == cpf),
        None
    )

    if cliente is None:
        print("Cliente não encontrado.")
        return

    print("\nFuncionários responsáveis:")
    listar_funcionarios()

    cpf_funcionario = input(
        "\nDigite o CPF do funcionário responsável: "
    ).strip()

    funcionario = next(
        (f for f in funcionarios if f.cpf == cpf_funcionario),
        None
    )

    if funcionario is None:
        print("Funcionário não encontrado.")
        return

    print("\nCarros disponíveis:")

    for carro in carros:
        if carro.disponivel:
            print(carro.exibir_dados())

    placa = input("\nDigite a placa do carro: ").strip()

    carro_escolhido = next(
        (c for c in carros if c.placa == placa and c.disponivel),
        None
    )

    if carro_escolhido is None:
        print("Carro não encontrado ou indisponível.")
        return

    dias = int(input("Quantos dias deseja alugar? "))

    locacao = Locacao(
        cliente, carro_escolhido, dias, funcionario
    )

    locacoes.append(locacao)

    salvar_locacoes()
    salvar_carros()

    print("\nLocação realizada com sucesso!")
    print(locacao.exibir_dados())
    print(f"Valor previsto: R$ {locacao.calcular_valor():.2f}")


def listar_locacoes():
    print("\n--- LOCAÇÕES CADASTRADAS ---")

    if not locacoes:
        print("Nenhuma locação cadastrada.")
        return

    for numero, locacao in enumerate(locacoes, start=1):
        print(f"\nLocação {numero}")
        print(locacao.exibir_dados())

        if locacao.valor_total is not None:
            print(f"Valor final: R$ {locacao.valor_total:.2f}")


def registrar_devolucao():
    print("\n--- REGISTRAR DEVOLUÇÃO ---")

    locacoes_ativas = [
        locacao for locacao in locacoes
        if locacao.status == "Ativa"
    ]

    if not locacoes_ativas:
        print("Não existem locações ativas.")
        return

    print("\nLocações ativas:")

    for numero, locacao in enumerate(locacoes_ativas, start=1):
        print(f"\n{numero} - {locacao.exibir_dados()}")

    escolha = int(input("\nEscolha o número da locação: "))

    if escolha < 1 or escolha > len(locacoes_ativas):
        print("Número de locação inválido.")
        return

    locacao = locacoes_ativas[escolha - 1]

    data_texto = input(
        "Data da devolução (DD/MM/AAAA) ou Enter para hoje: "
    ).strip()

    if data_texto:
        data_devolucao = datetime.strptime(
            data_texto, "%d/%m/%Y"
        ).date()
    else:
        data_devolucao = date.today()

    resultado = locacao.devolver_carro(data_devolucao)

    # Cria o registro do pagamento
    pagamento = Pagamento(
        locacao,
        resultado["valor_aluguel"],
        resultado["multa"],
        resultado["comissao"]
    )

    pagamentos.append(pagamento.para_dicionario())

    salvar_locacoes()
    salvar_carros()
    salvar_pagamentos()

    print("\n--- RESUMO DA DEVOLUÇÃO ---")
    print(f"Dias de atraso: {resultado['dias_atraso']}")
    print(f"Valor do aluguel: R$ {resultado['valor_aluguel']:.2f}")
    print(f"Multa: R$ {resultado['multa']:.2f}")
    print(f"Comissão: R$ {resultado['comissao']:.2f}")
    print(f"Valor total: R$ {resultado['valor_total']:.2f}")
    print("Pagamento registrado no histórico.")
    print("Carro devolvido e disponível para nova locação!")


def consultar_comissoes():
    print("\n--- HISTÓRICO DE COMISSÕES ---")

    if not pagamentos:
        print("Nenhum pagamento registrado.")
        return

    for funcionario in funcionarios:
        total = sum(
            pagamento["comissao"]
            for pagamento in pagamentos
            if pagamento.get("funcionario_cpf") == funcionario.cpf
        )

        print(
            f"{funcionario.nome} | "
            f"Matrícula: {funcionario.matricula} | "
            f"Comissões: R$ {total:.2f}"
        )

    print("\n--- PAGAMENTOS REGISTRADOS ---")

    for pagamento in pagamentos:
        print(
            f"Cliente: {pagamento['cliente_cpf']} | "
            f"Aluguel: R$ {pagamento['valor_aluguel']:.2f} | "
            f"Multa: R$ {pagamento['multa']:.2f} | "
            f"Comissão: R$ {pagamento['comissao']:.2f} | "
            f"Total: R$ {pagamento['valor_total']:.2f} | "
            f"Data: {pagamento['data_pagamento']}"
        )


def menu():
    while True:
        print("\n========== LOCADORA DE CARROS ==========")
        print("1 - Cadastrar cliente")
        print("2 - Listar clientes")
        print("3 - Cadastrar carro")
        print("4 - Listar carros")
        print("5 - Realizar locação")
        print("6 - Listar locações")
        print("7 - Registrar devolução")
        print("8 - Cadastrar funcionário")
        print("9 - Listar funcionários")
        print("10 - Consultar comissões")
        print("0 - Sair")
        print("========================================")

        opcao = input("Escolha uma opção: ").strip()

        try:
            if opcao == "1":
                cadastrar_cliente()

            elif opcao == "2":
                listar_clientes()

            elif opcao == "3":
                cadastrar_carro()

            elif opcao == "4":
                listar_carros()

            elif opcao == "5":
                realizar_locacao()

            elif opcao == "6":
                listar_locacoes()

            elif opcao == "7":
                registrar_devolucao()

            elif opcao == "8":
                cadastrar_funcionario()

            elif opcao == "9":
                listar_funcionarios()

            elif opcao == "10":
                consultar_comissoes()

            elif opcao == "0":
                print("Sistema encerrado. Até logo!")
                break

            else:
                print("Opção inválida. Tente novamente.")

        except LocadoraError as erro:
            print(f"Erro na operação: {erro}")

        except ValueError as erro:
            print(f"Entrada inválida: {erro}")

        except OSError as erro:
            print(f"Erro ao acessar os arquivos: {erro}")


if __name__ == "__main__":
    carregar_cadastros()
    menu()
