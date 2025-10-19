from .functions import saque, deposito, cadastrar_usuario, cadastrar_conta, busca_usuario

def main():

    menu = """
    [c] Cadastrar Usuário
    [r] Registrar Conta
    [d] Depositar
    [s] Sacar
    [e] Extrato
    [q] Sair

    => """

    AGENCIA = "0001"
    LIMITE_SAQUES = 3


    saldo = 0
    extrato = ""
    limite = 500
    numero_saques = 0
    usuarios = []
    contas = []


    while True:

        opcao = input(menu)

        if opcao == "d":
            deposito_resp = deposito(saldo, extrato)
            if deposito_resp[1]:
                saldo, extrato = deposito_resp[0], deposito_resp[1]
                print(f"\nDepósito realizado com sucesso!\nValor em conta: R${saldo}")
            else:
                print("\nValor inválido!")


        elif opcao == "s":
            saque_resp = saque(saldo=saldo, extrato=extrato, numero_saques=numero_saques, limite=limite, LIMITE_SAQUES=LIMITE_SAQUES)
            if saque_resp[1]:
                saldo, extrato = saque_resp[0], saque_resp[1]
                numero_saques += 1
                print(f"\nSaque realizado com sucesso!\nValor em conta: R${saldo}")
            else:
                print(saque_resp[0])
        
        elif opcao == "c":
            print(cadastrar_usuario(usuarios)[0])

        elif opcao == "r":
            num_contas = len(contas) + 1
            
            cadastrar_conta_resp = cadastrar_conta(AGENCIA, num_contas, usuarios)
            if cadastrar_conta_resp[1]:
                contas.append(cadastrar_conta_resp[0])
                print("\n#### Usuário cadastrado com suscesso. ####")
            else:
                print(cadastrar_conta_resp[0])

        elif opcao == "e":
            print("\n================ EXTRATO ================")
            print("Não foram realizadas movimentações." if not extrato else extrato)
            print(f"\nSaldo: R$ {saldo:.2f}")
            print("==========================================")

        elif opcao == "q":
            break

        else:
            print("Operação inválida, por favor selecione novamente a operação desejada.")


if __name__ == "__main__":
    main()
