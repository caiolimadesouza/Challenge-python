usuarios = []
extrato = []

transportes = (
    ("Onibus municipal", 4.40),
    ("Metro", 5.00),
    ("Trem", 5.00),
    ("Bilhete integrado", 8.80)
)


def mostrar_titulo():
    print("=" * 50)
    print("SOULUP - PONTOS PARA TRANSPORTE PUBLICO")
    print("=" * 50)


def ler_texto(mensagem):
    texto = input(mensagem).strip()

    while texto == "":
        print("Erro: este campo nao pode ficar vazio.")
        texto = input(mensagem).strip()

    return texto


def ler_numero_inteiro(mensagem, minimo):
    while True:
        try:
            numero = int(input(mensagem))

            if numero < minimo:
                print("Erro: digite um numero maior ou igual a", minimo)
            else:
                return numero
        except ValueError:
            print("Erro: digite apenas numeros inteiros.")


def ler_opcao_menu():
    while True:
        try:
            opcao = int(input("Escolha uma opcao: "))
            return opcao
        except ValueError:
            print("Erro: digite apenas o numero da opcao.")


def buscar_usuario(cpf):
    for usuario in usuarios:
        if usuario["cpf"] == cpf:
            return usuario

    return None


def cadastrar_usuario():
    print("\n--- CADASTRAR USUARIO ---")
    nome = ler_texto("Digite o nome do usuario: ")
    cpf = ler_texto("Digite o CPF do usuario: ")

    usuario_encontrado = buscar_usuario(cpf)

    if usuario_encontrado is not None:
        print("Erro: ja existe um usuario cadastrado com este CPF.")
    else:
        novo_usuario = {
            "nome": nome,
            "cpf": cpf,
            "pontos": 1000
        }

        usuarios.append(novo_usuario)
        extrato.append("Cadastro criado para " + nome + " com 1000 pontos iniciais.")
        print("Usuario cadastrado com sucesso!")
        print("Bonus inicial: 1000 pontos")


def listar_usuarios():
    print("\n--- USUARIOS CADASTRADOS ---")

    if len(usuarios) == 0:
        print("Nenhum usuario cadastrado.")
    else:
        for usuario in usuarios:
            print("Nome:", usuario["nome"])
            print("CPF:", usuario["cpf"])
            print("Pontos:", usuario["pontos"])
            print("-" * 30)


def consultar_saldo():
    print("\n--- CONSULTAR SALDO ---")
    cpf = ler_texto("Digite o CPF do usuario: ")
    usuario = buscar_usuario(cpf)

    if usuario is None:
        print("Usuario nao encontrado.")
    else:
        print("Usuario:", usuario["nome"])
        print("Saldo atual:", usuario["pontos"], "pontos")


def mostrar_transportes():
    print("\n--- OPCOES DE TRANSPORTE ---")

    for i in range(len(transportes)):
        nome = transportes[i][0]
        valor = transportes[i][1]
        pontos = calcular_pontos(valor)

        print(i + 1, "-", nome)
        print("Valor: R$", format(valor, ".2f"))
        print("Custo em pontos:", pontos)
        print("-" * 30)


def calcular_pontos(valor):
    pontos = int(valor * 100)
    return pontos


def gerar_codigo_voucher(cpf, nome_transporte):
    parte_cpf = cpf[-3:]
    parte_transporte = nome_transporte[:3].upper()
    numero = len(extrato) + 1

    codigo = "VOU-" + parte_transporte + "-" + parte_cpf + "-" + str(numero)
    return codigo


def comprar_voucher():
    print("\n--- COMPRAR VOUCHER ---")

    if len(usuarios) == 0:
        print("Antes de comprar, cadastre pelo menos um usuario.")
        return

    cpf = ler_texto("Digite o CPF do usuario: ")
    usuario = buscar_usuario(cpf)

    if usuario is None:
        print("Usuario nao encontrado.")
        return

    mostrar_transportes()
    opcao = ler_numero_inteiro("Digite o numero do transporte desejado: ", 1)

    if opcao > len(transportes):
        print("Erro: transporte inexistente.")
        return

    transporte_escolhido = transportes[opcao - 1]
    nome_transporte = transporte_escolhido[0]
    valor_transporte = transporte_escolhido[1]
    pontos_necessarios = calcular_pontos(valor_transporte)

    print("Transporte escolhido:", nome_transporte)
    print("Pontos necessarios:", pontos_necessarios)
    print("Saldo do usuario:", usuario["pontos"])

    if usuario["pontos"] >= pontos_necessarios:
        usuario["pontos"] = usuario["pontos"] - pontos_necessarios
        codigo = gerar_codigo_voucher(cpf, nome_transporte)

        mensagem = (
            usuario["nome"] + " comprou voucher de " + nome_transporte
            + " por " + str(pontos_necessarios) + " pontos. Codigo: " + codigo
        )

        extrato.append(mensagem)
        print("Compra realizada com sucesso!")
        print("Codigo do voucher:", codigo)
        print("Novo saldo:", usuario["pontos"], "pontos")
    else:
        print("Saldo insuficiente para comprar este voucher.")


def adicionar_pontos():
    print("\n--- ADICIONAR PONTOS ---")

    if len(usuarios) == 0:
        print("Antes de adicionar pontos, cadastre pelo menos um usuario.")
        return

    cpf = ler_texto("Digite o CPF do usuario: ")
    usuario = buscar_usuario(cpf)

    if usuario is None:
        print("Usuario nao encontrado.")
        return

    pontos = ler_numero_inteiro("Digite quantos pontos deseja adicionar: ", 1)
    usuario["pontos"] = usuario["pontos"] + pontos

    extrato.append(usuario["nome"] + " recebeu " + str(pontos) + " pontos.")
    print("Pontos adicionados com sucesso!")
    print("Novo saldo:", usuario["pontos"], "pontos")


def ver_extrato():
    print("\n--- EXTRATO DO SISTEMA ---")

    if len(extrato) == 0:
        print("Nenhuma movimentacao realizada.")
    else:
        for i in range(len(extrato)):
            print(i + 1, "-", extrato[i])


def mostrar_resumo_projeto():
    print("\n--- RESUMO DO PROJETO ---")
    print("Projeto: SoulUp - Utilizacao de pontos para transporte publico")
    print("Objetivo: permitir que usuarios troquem pontos por vouchers de transporte.")
    print("Justificativa: conectar beneficios digitais com impacto real no mundo fisico.")
    print("Beneficios esperados:")
    print("- Incentivo ao uso de transporte publico")
    print("- Reducao de custos para o usuario")
    print("- Organizacao clara de pontos e vouchers")
    print("- Possibilidade futura de integracao com sistemas reais")


def mostrar_menu():
    print("\nMENU PRINCIPAL")
    print("1 - Cadastrar usuario")
    print("2 - Listar usuarios")
    print("3 - Consultar saldo")
    print("4 - Ver opcoes de transporte")
    print("5 - Comprar voucher com pontos")
    print("6 - Adicionar pontos")
    print("7 - Ver extrato")
    print("8 - Resumo do projeto")
    print("0 - Sair")


def executar_sistema():
    mostrar_titulo()

    while True:
        mostrar_menu()
        opcao = ler_opcao_menu()

        match opcao:
            case 1:
                cadastrar_usuario()
            case 2:
                listar_usuarios()
            case 3:
                consultar_saldo()
            case 4:
                mostrar_transportes()
            case 5:
                comprar_voucher()
            case 6:
                adicionar_pontos()
            case 7:
                ver_extrato()
            case 8:
                mostrar_resumo_projeto()
            case 0:
                print("Obrigado por usar o sistema SoulUp!")
                break
            case _:
                print("Opcao invalida. Escolha uma opcao do menu.")


executar_sistema()
