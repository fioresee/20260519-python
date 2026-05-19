# Listas
# Coleção flexível
# Indexação
#               0        1        2          # índice positivo
minhaLista = ["café", "açúcar", "água"]
#              -3       -2        -1         # índice negativo
print(minhaLista)
print(f"Primeiro elemento: {minhaLista[0]}")
print(f"Último elemento com índice negativo: {minhaLista[-1]}")  # Dá pra acessar o último elemento tanto com o índice negativo
print(f"Último elemento com índice positivo: {minhaLista[2]}")   # quanto com o positivo.


print("\n")
#               0        1        2         3           4       # índice positivo
minhaLista = ["café", "açúcar", "água", "chantilly", "canela"]
#               -5       -4       -3        -2          -1      # índice negativo
print(minhaLista)


# Slicing - Fatiamento
# SINTAXE: lista[inicio:fim-1:pulo] - o mesmo raciocínio que o RANGE          # índice positivo
print("\n")
parteLista = minhaLista[2:] #Não é necessário informar o final, só precisa colocar o : para ir até o final
print(parteLista)


# SINTAXE: lista[inicio:fim-1:pulo] - o mesmo raciocínio que o RANGE         # índice negativo
parteLista = minhaLista[-3:] #Não é necessário informar o final, só precisa colocar o : para ir até o final

# Invertendo a lista
print("\n")
print(f"Lista invertida: {minhaLista[3:1-1:-1]}")   # O "pulo" se torna -1, para inverter

#Pulando itens de 2 em 2
print("\n")
print(f"Pulando itens na lista: {minhaLista[0::2]}")


# Concatenação
# Juntar duas listas
complementos = ["raspas de limão"]
print("\n")
minhaLista = minhaLista + complementos    # esse jeito de concatenar
print(minhaLista)

maisElementos = ["pimenta"]
minhaLista.extend(maisElementos)          # esse outro jeito de concatenar
print(minhaLista)



# Alteração

minhaLista[5] = "raspas de laranja"
print(minhaLista)



# Inclusão
# Incluindo itens na lista
minhaLista.append("gengibre")
print(minhaLista)



# insert - insere em uma posição
minhaLista.insert(3, "chocolate em pó")
print(minhaLista)



# Exclusão
# .pop() retira o ultimo elemento
minhaLista.pop()
print(minhaLista)

#.pop(x) retira o elemento x da lista
minhaLista.pop(3)
print(minhaLista)

# del Lista - apaga a lista inteira
del minhaLista



# Sort
# .sort() - ordena em ordem alfabética
print("\n")
minhaLista = ['café', 'açúcar', 'água', 'chocolate em pó', 'chantilly', 'canela', 'raspas de laranja', 'pimenta', 'gengibre']
minhaLista.sort()
print(f"A lista em ordem alfabética: {minhaLista}")




# Ordem aleatória
import random

teste = ['café', 'açúcar', 'água', 'chocolate em pó', 'chantilly', 'canela', 'raspas de laranja', 'pimenta', 'gengibre']
print(teste)
print(f"Tamanho da lista: {len(teste)}")
aleatorio = []
indices_sorteados = []
while len(aleatorio) != len(teste):                 # Garante que no final as duas listas tenham a mesma quantidade de elementos
    indice_sorteado = random.randint(0,8)
    if indice_sorteado not in indices_sorteados:
        aleatorio.append(teste[indice_sorteado])
    indices_sorteados.append(indice_sorteado)
print(aleatorio)




# Uma matriz nada mais é que uma lista dentro de uma lista

matriz = [[0, 1, 2], [3, 4, 5]]
print(matriz)

print("Alterando o valor '2' para '8'")
matriz[0][2] = 8            # o valor 2 está na linha 0 coluna 2
print(matriz)


print("Imprimindo elemento a elemento")
for linha in matriz:
    for coluna in linha:
        print(coluna)



print("Imprimindo no formato matriz")          # 0 1 8
for linha in matriz:                           # 3 4 5
    for coluna in linha:
        print(coluna, end="\t")                # \t é de tab
    print()