# A. Mensagem de boas-vindas
print("Bem vindo a Fábrica de Camisetas do Rodrigo Galvan")

# B. Função para escolha do modelo
def escolha_modelo():
    while True:
        print("\nEntre com o modelo desejado")
        print("MCS - Manga Curta Simples")
        print("MLS - Manga Longa Simples")
        print("MCE - Manga Curta Com Estampa")
        print("MLE - Manga Longa Com Estampa")
        
        modelo = input(">>").upper().strip()
        
        if modelo == "MCS":
            return 1.80
        elif modelo == "MLS":
            return 2.10
        elif modelo == "MCE":
            return 2.90
        elif modelo == "MLE":
            return 3.20
        else:
            print("Escolha inválida, entre com o modelo novamente")

# C. Função para número de camisetas
def num_camisetas():
    while True:
        try:
            quantidade = int(input("\nEntre com o número de camisetas: "))
            
            if quantidade > 20000:
                print("Não aceitamos tantas camisetas de uma vez.")
                print("Por favor, entre com o número de camisetas novamente.")
                continue
            
            # Aplicar descontos
            if quantidade < 20:
                return quantidade  # Sem desconto
            elif quantidade >= 20 and quantidade < 200:
                return quantidade * 0.95  # 5% de desconto
            elif quantidade >= 200 and quantidade < 2000:
                return quantidade * 0.93  # 7% de desconto
            elif quantidade >= 2000 and quantidade <= 20000:
                return quantidade * 0.88  # 12% de desconto
                
        except ValueError:
            print("Por favor, digite um número válido.")
            continue

# D. Função para escolha do frete
def frete():
    while True:
        print("\nEscolha o tipo de frete:")
        print("1 - Frete por Sedex - R$ 200.00")
        print("2 - Frete por transportadora - R$ 100.00")
        print("0 - Retirar pedido na fábrica - R$ 0.00")
        
        opcao_frete = input(">>").strip()
        
        if opcao_frete == "1":
            return 100.00
        elif opcao_frete == "2":
            return 200.00
        elif opcao_frete == "0":
            return 0.00
        else:
            print("Opção inválida. Tente novamente.")

# E. Código principal (main)
# Chamar as funções e calcular o total
valor_modelo = escolha_modelo()
quantidade_com_desconto = num_camisetas()
valor_frete = frete()

# Calcular o total a pagar
total = (valor_modelo * quantidade_com_desconto) + valor_frete

# Exibir o resultado final
print(f"\nTotal: R$ {total:.2f} (Modelo: {valor_modelo:.2f} * Quantidade(com desconto): {quantidade_com_desconto:.0f} + frete: {valor_frete:.2f})")
