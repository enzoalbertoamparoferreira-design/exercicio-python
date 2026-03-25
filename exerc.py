total_familias = 0
soma_salario = 0
soma_filhos = 0
maior_salario = 0
menor_salario = 0

while True:
    print("\nCódigo | Descrição")
    print("  1    | Adicionar família")
    print("  2    | Sair e exibir resultados")
    
    opcao = int(input("Digite a opção desejada: "))
    
    if opcao == 1:
        salario = float(input("Salário: R$ "))
        filhos = int(input("Número de filhos: "))
        
        # Se for a primeira família, o salário é o maior e o menor ao mesmo tempo
        if total_familias == 0:
            maior_salario = salario
            menor_salario = salario
        else:
            if salario > maior_salario:
                maior_salario = salario
            if salario < menor_salario:
                menor_salario = salario
                
        total_familias += 1
        soma_salario += salario
        soma_filhos += filhos
        
    elif opcao == 2:
        print("\n--- RESULTADOS ---")
        if total_familias > 0:
            media_salario = soma_salario / total_familias
            media_filhos = soma_filhos / total_familias
            
            print(f"a) Total de famílias: {total_familias}")
            print(f"b) Média do salário: R$ {media_salario:.2f}")
            print(f"c) Média de filhos: {media_filhos:.1f}")
            print(f"d) Maior salário: R$ {maior_salario:.2f}")
            print(f"e) Menor salário: R$ {menor_salario:.2f}")
        else:
            print("Nenhum dado foi inserido.")
        break
        
    else:
        print("Opção inválida! Digite 1 ou 2.")