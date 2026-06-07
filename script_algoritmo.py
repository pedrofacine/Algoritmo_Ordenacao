import time
import random
import math
import matplotlib.pyplot as plt

random.seed(42)
vet_1000   = [random.randint(1, 100000) for _ in range(1000)]
vet_10000  = [random.randint(1, 100000) for _ in range(10000)]
vet_100000 = [random.randint(1, 100000) for _ in range(100000)]

tamanhos = [1000, 10000, 100000]
vetores  = [vet_1000, vet_10000, vet_100000]


def insertion_sort(arr):
    lista = arr[:]
    trocas = 0
    for i in range(1, len(lista)):
        chave = lista[i]
        j = i - 1
        while j >= 0 and lista[j] > chave:
            lista[j + 1] = lista[j]
            j -= 1
            trocas += 1
        lista[j + 1] = chave
    return lista, trocas

movimentacoes_merge = 0

def merge_sort(arr):
    global movimentacoes_merge
    if len(arr) <= 1:
        return arr
    meio = len(arr) // 2
    esq  = merge_sort(arr[:meio])
    dir  = merge_sort(arr[meio:])
    return merge(esq, dir)

def merge(esq, dir):
    global movimentacoes_merge
    resultado = []
    i = j = 0
    while i < len(esq) and j < len(dir):
        if esq[i] <= dir[j]:
            resultado.append(esq[i])
            i += 1
        else:
            resultado.append(dir[j])
            j += 1
        movimentacoes_merge += 1
    resultado.extend(esq[i:])
    resultado.extend(dir[j:])
    movimentacoes_merge += len(esq[i:]) + len(dir[j:])
    return resultado

trocas_quick = 0

def quick_sort(arr, baixo=0, alto=None):
    if alto is None:
        alto = len(arr) - 1
    if baixo < alto:
        pivo = particionar(arr, baixo, alto)
        quick_sort(arr, baixo, pivo - 1)
        quick_sort(arr, pivo + 1, alto)

def particionar(arr, baixo, alto):
    global trocas_quick
    pivo = arr[alto]
    i = baixo - 1
    for j in range(baixo, alto):
        if arr[j] <= pivo:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
            trocas_quick += 1
    arr[i + 1], arr[alto] = arr[alto], arr[i + 1]
    trocas_quick += 1
    return i + 1

def medir(algoritmo, vetor, repeticoes=3):
    tempos = []
    contagem = 0
    for _ in range(repeticoes):
        copia = vetor[:]
        inicio = time.time()
        if algoritmo == 'insertion':
            _, contagem = insertion_sort(copia)
        elif algoritmo == 'merge':
            global movimentacoes_merge
            movimentacoes_merge = 0
            merge_sort(copia)
            contagem = movimentacoes_merge
        elif algoritmo == 'quick':
            global trocas_quick
            trocas_quick = 0
            quick_sort(copia)
            contagem = trocas_quick
        fim = time.time()
        tempos.append(fim - inicio)

    media  = sum(tempos) / len(tempos)
    desvio = math.sqrt(sum((t - media) ** 2 for t in tempos) / len(tempos))
    return tempos, media, desvio, contagem


algoritmos = ['insertion', 'merge', 'quick']
nomes      = ['Insertion Sort', 'Merge Sort', 'Quick Sort']

medias     = {nome: [] for nome in nomes}
contagens  = {nome: [] for nome in nomes}

for alg, nome in zip(algoritmos, nomes):
    print(f"  {nome}")
    for i, (tam, vet) in enumerate(zip(tamanhos, vetores)):
        tempos, media, desvio, cont = medir(alg, vet)
        medias[nome].append(media)
        contagens[nome].append(cont)
        print(f"  n={tam:>7} | "
              f"t1={tempos[0]:.6f}s  t2={tempos[1]:.6f}s  t3={tempos[2]:.6f}s | "
              f"média={media:.6f}s  dp={desvio:.6f}s  ops={cont}")


fig, axes = plt.subplots(1, 2, figsize=(13, 5))

for nome in nomes:
    axes[0].plot(tamanhos, medias[nome], marker='o', label=nome)
axes[0].set_title('Tempo Médio de Execução')
axes[0].set_xlabel('Tamanho do vetor')
axes[0].set_ylabel('Tempo (s)')
axes[0].set_xscale('log')
axes[0].set_yscale('log')
axes[0].legend()
axes[0].grid(True)

for nome in nomes:
    axes[1].plot(tamanhos, contagens[nome], marker='s', label=nome)
axes[1].set_title('Trocas / Movimentações')
axes[1].set_xlabel('Tamanho do vetor')
axes[1].set_ylabel('Quantidade de operações')
axes[1].set_xscale('log')
axes[1].legend()
axes[1].grid(True)

plt.suptitle('Comparação de Algoritmos de Ordenação')
plt.tight_layout()
plt.savefig('grafico_ordenacao.png', dpi=150)
plt.show()