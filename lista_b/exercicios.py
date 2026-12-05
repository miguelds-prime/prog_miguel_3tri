"""Lista B - ordenacao, dois indices e janela, contagem por chave.

NAO mude o nome deste arquivo nem a assinatura das funcoes.
Escreva sua solucao no lugar do 'pass'.

Nos exercicios de ordenacao, NAO use sorted() nem list.sort().
Onde o enunciado pede lista nova, preserve a lista recebida.
bubble_sort e selection_sort devolvem (lista_ordenada, comparacoes, trocas),
o mesmo contrato da aula05.
"""

# ---------- Bloco 1: ordenacao ----------

def passagem_bubble(lista):
    a = lista.copy()
    n = len(a)
    for i in range(n - 1):
        if a[i] > a[i + 1]:
            a[i], a[i + 1] = a[i + 1], a[i]
    return a
    pass


def bubble_sort(lista):
    a = lista.copy()
    comparacoes = 0
    trocas = 0
    n = len(a)

    for fim in range(n - 1, 0, -1):
        trocou = False
        for i in range(fim):
            comparacoes = comparacoes + 1
            if a[i] > a[i + 1]:
                a[i], a[i + 1] = a[i + 1], a[i]
                trocas = trocas + 1
                trocou = True
        if not trocou:
            break

    return a, comparacoes, trocas
    pass


def selection_sort(lista):
    a = lista.copy()
    comparacoes = 0
    trocas = 0
    n = len(a)

    for inicio in range(n):
        menor = inicio
        for i in range(inicio + 1, n):
            comparacoes = comparacoes + 1
            if a[i] < a[menor]:
                menor = i
        if menor != inicio:
            a[inicio], a[menor] = a[menor], a[inicio]
            trocas = trocas + 1

    return a, comparacoes, trocas
    pass


def insertion_sort(lista):
    a = lista.copy()
    n = len(a)

    for i in range(1, n):
        atual = a[i]
        j = i - 1
        while j >= 0 and a[j] > atual:
            a[j + 1] = a[j]
            j = j - 1
        a[j + 1] = atual

    return a
    pass


def quicksort(lista):
    if len(lista) <= 1:
        return lista.copy()

    pivo = lista[len(lista) // 2]
    menores = []
    iguais = []
    maiores = []

    for valor in lista:
        if valor < pivo:
            menores.append(valor)
        elif valor > pivo:
            maiores.append(valor)
        else:
            iguais.append(valor)

    return quicksort(menores) + iguais + quicksort(maiores)
    pass


# ---------- Bloco 2: dois indices e janela ----------

def eh_palindromo(texto):
    esquerda = 0
    direita = len(texto) - 1

    while esquerda < direita:
        if texto[esquerda] != texto[direita]:
            return False
        esquerda = esquerda + 1
        direita = direita - 1

    return True
    pass


def par_que_soma(lista, alvo):
    esquerda = 0
    direita = len(lista) - 1

    while esquerda < direita:
        soma = lista[esquerda] + lista[direita]
        if soma == alvo:
            return esquerda, direita
        if soma < alvo:
            esquerda = esquerda + 1
        else:
            direita = direita - 1

    return -1, -1
    pass


def remove_repetidos_ordenada(lista):
    if len(lista) == 0:
        return []

    resultado = [lista[0]]
    for i in range(1, len(lista)):
        if lista[i] != resultado[-1]:
            resultado.append(lista[i])

    return resultado
    pass


def soma_maxima_janela(lista, k):
    soma = 0
    for i in range(k):
        soma = soma + lista[i]

    maior = soma
    for fim in range(k, len(lista)):
        soma = soma + lista[fim] - lista[fim - k]
        if soma > maior:
            maior = soma

    return maior
    pass


def conta_janelas_acima(lista, k, limite):
    soma = 0
    for i in range(k):
        soma = soma + lista[i]

    quantidade = 0
    if soma > limite:
        quantidade = quantidade + 1

    for fim in range(k, len(lista)):
        soma = soma + lista[fim] - lista[fim - k]
        if soma > limite:
            quantidade = quantidade + 1

    return quantidade
    pass


# ---------- Bloco 3: contagem por chave ----------

def conta_frequencias(lista):
    frequencias = {}
    for valor in lista:
        if valor in frequencias:
            frequencias[valor] = frequencias[valor] + 1
        else:
            frequencias[valor] = 1
    return frequencias
    pass


def mais_frequente(lista):
    frequencias = conta_frequencias(lista)
    melhor = lista[0]

    for valor in lista:
        if frequencias[valor] > frequencias[melhor]:
            melhor = valor

    return melhor
    pass


def primeiro_unico(lista):
    frequencias = conta_frequencias(lista)

    for valor in lista:
        if frequencias[valor] == 1:
            return valor

    return None
    pass
