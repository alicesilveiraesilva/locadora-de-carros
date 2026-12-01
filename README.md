# locadora-de-carros
Sistema de locação de veículos desenvolvido em Python com Programação Orientada a Objetos.
O Sistema de Gestão de Locadora de Veículos é uma aplicação desenvolvida em linguagem Python 
sob os paradigmas da Programação Orientada a Objetos (POO), com o objetivo de automatizar o controle operacional de locação de automóveis.
O escopo do sistema abrange cinco funcionalidades principais integradas por meio de uma interface interativa via terminal (CLI):
Cadastro de Pessoas: Registro unificado de clientes e funcionários por meio de uma estrutura de herança (Pessoa como superclasse de Cliente e Funcionario), evitando redundância de dados.
Gerenciamento de Frota: Cadastro de veículos (Carro) com controle encapsulado de atributos técnicos (marca, modelo, ano, cor, placa e valor da diária) e monitoramento de disponibilidade em tempo real.
Realização de Locação: Associação transacional (Aluguel) entre cliente, funcionário e veículo disponível, realizando a validação de estado, o cálculo automático do valor total com base na quantidade de diárias e o bloqueio imediato do carro alugado.
Devolução de Veículos: Encerramento de contratos de locação ativos e liberação automática do automóvel para novas operações.
Consulta e Listagem: Exibição formatada e polimórfica dos registros de pessoas, veículos e históricos de aluguéis em tempo de execução.
