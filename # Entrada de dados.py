# Entrada de dados 
num1 = int(input("Digite o primeiro número: "))
num2 = int(input("Digite o segundo número: "))
           
# Cálculos
        
soma= num1 + num2 
produto = num1 * num2
media = (num1 + num2) / 2
# Menor Maior 
menor = min(num1, num2)
maior = max(num1, num2)
# Verificação de igualdade 
iguais = (num1, num2)
# Saída (uma linha para cada resultado)
print(f"Soma:, {soma}")
print(f"produto:, {produto}")
print(f"media:, {media}") 
print(f"menor valor:, {menor}")
print(f"maior valor:, {maior}")
if num1 == num2:
  print("Os números são iguais")
  