def saque(*, saldo: float, extrato: str, numero_saques: int, limite: float, LIMITE_SAQUES: int) -> tuple:


    if numero_saques >= LIMITE_SAQUES:
        return ("\nLimite de saques atigindo!", 0)
    else:
        valor = float(input("\nInforme o valor do saque: "))

    if valor > saldo:
        return ("\nSaldo insuficiente!", 0)
    elif valor > limite:
        return ("\nValor maior que o limite para saques!", 0)
    elif valor < saldo:
        saldo -= valor
        extrato += f"Saque: R$ {valor:.2f}\n"
        return (saldo, extrato)
    else:
        return ("\nValor inválido", 0)


def deposito(saldo: float, extrato: str, /) -> tuple:

    valor = float(input("\nDigite o valor do depósito: "))

    if valor > 0:
        saldo += valor
        extrato += f"Depósito: R$ {valor:.2f}\n"
        return (saldo, extrato)
    else:
        return ("Valor inválido", 0)


def cadastrar_usuario(usuarios: list) -> int:
    cpf = input("Informe seu cpf: ")
    usuario = busca_usuario(cpf, usuarios)

    if usuario:
        return ("\nUsuário já cadastrado!", 0)
    
    nome = input("Infome seu nome completo: ")
    data_de_nascimento = input("Informe sua data de nascimento. Exemplo (dd-mm-aaaa): ")
    endereco = input("Informe seu endereço. Exemplo (Rua/Avenida, Número, Bairro, Cidade, UF): ")

    usuarios.append({"nome": nome, "cpf": cpf, "data_de_nascimento": data_de_nascimento, "endereco": endereco})

    return ("\n#### Usuário cadastrado com sucesso. ####", usuarios)


def cadastrar_conta(agencia: int, conta: int, usuarios: list) -> tuple:
    cpf = input("\nInforme o cpf do usuário: ")
    usuario = busca_usuario(cpf, usuarios)

    if usuario:
        return ({"cpf": cpf, "agencia": agencia, "conta": conta}, 1)
    
    return ("\n#### Operação falhou! Usuário não encontrado!", 0)


def busca_usuario(cpf, usuarios):
    return [usuario for usuario in usuarios if usuario['cpf'] == cpf]
