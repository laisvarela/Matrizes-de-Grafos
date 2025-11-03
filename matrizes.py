# Código em ambas funções:

# ma = [[0 for _ in range(n)] for _ in range(n)] -> cria uma matriz n x n preenchida com zeros
# sep = ',' if any(',' in a for a in arestas) else '-' -> Detecta separador (orientado ou não)

# i = vertices.index(saida)
# j = vertices.index(entrada)
    # Encontra os índices desses vértices de entrada e saída 
    # e incrementa +1 na célula correspondente

# Constrói a matiz adjacência
def matriz_adjacencia(vertices, arestas):
    n = len(vertices)
    ma = [[0 for _ in range(n)] for _ in range(n)]
    sep = ',' if any(',' in a for a in arestas) else '-'
    for aresta in arestas:
        saida, entrada = aresta.split(sep)
        i = vertices.index(saida)
        j = vertices.index(entrada)
        ma[i][j] += 1
        # Se não orientado e não é laço
        if sep == '-' and saida != entrada:
            ma[j][i] += 1
    return ma

# Constrói a matriz incidencia
def matriz_incidencia(vertices, arestas):
    n = len(vertices)
    m = len(arestas)
    mi = [[0 for _ in range(m)] for _ in range(n)]
    sep = ',' if any(',' in a for a in arestas) else '-'
    for k, aresta in enumerate(arestas):
        saida, entrada = aresta.split(sep)
        i = vertices.index(saida)
        j = vertices.index(entrada)
        if sep == ',':
            # Orientado: -1 para saida, +1 para entrada, 0 n/a
            mi[i][k] = -1
            mi[j][k] = 1
        else:
            # Não orientado: 1 para ambos (laço: 2 para o vértice), 0 n/a
            if saida == entrada:
                mi[i][k] = 2
            else:
                mi[i][k] = 1
                mi[j][k] = 1
    return mi
