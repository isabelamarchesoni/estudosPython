contato = {}  #dicionário vazio

while True:  
    print("AGENDA TELEFÔNICA")
    print("1. Cadastrar um contato")
    print("2. Buscar um contato")
    print("3. Excluir um contato")
    print("4. Sair")

    opcao = input("Escolha uma opção: ")

    #CADASTRAR UM CONTATO 
    if opcao == "1":  
        chave = input("Digite o nome do contato: ")  #pede chave (nome)
        valor = input("Digite o número do contato: ")  #pede valor (número)
        contato[chave] = valor

        if chave in contato:  #verifica se já existe o contato
            print('Esse contato já existe!')
            valor = input("Digite o novo número do contato: ")  #solicita novo número
        contato[chave] = valor 
        print(f"Número do contato atualizado")

    #BUSCAR UM CONTATO
    elif opcao == "2":  
        buscaNome = input("Digite o nome do contato que deseja procurar: ")  #pede chave (nome) pra buscar

        if buscaNome in contato:
            print(f"Número do contato encontrado: {contato[buscaNome]}")
        else:
            print("Contato não encontrado!")

    #EXCLUIR UM CONTATO
    elif opcao == "3": 
        excluirNome = input("Digite o nome do contato que deseja excluir: ")  #pede nome para excluir

        if excluirNome in contato:
            del contato[excluirNome]  #remove o contato do dicionário
            print(f"Contato  excluído com sucesso!")
        else:
            print("Contato não encontrado para exclusão.")

    #SAIR
    elif opcao == "4":  
        print("Até logo")
        break 
    else:
        print("Opção inválida! Por favor, escolha outra opção.")