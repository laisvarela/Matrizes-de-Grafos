import re 
from collections import Counter

# Desenha o grafo de matriz adjacência (vértice vs vértice)
def desenho_ma(ma, vertices):
    print("\n🔸 Matriz de Adjacência:")
    print("   "+ " ".join(vertices))
    for i, linha in enumerate(ma):
        print(f"{vertices[i]}: " + " ".join(str(x) for x in linha))

# Desnha o grafo de matriz incidência (vértice vs aresta)
def desenho_mi(mi, vertices, arestas):
    print("\n🔸 Matriz de Incidência:")
    # Gera nomes das arestas: remove separador e junta os vértices
    nomes_arestas = [a.replace(',', '').replace('-', '') for a in arestas]
    print("   " + "  ".join(nomes_arestas))
    for i, linha in enumerate(mi):
        print(f"{vertices[i]}:  " + "  ".join(str(x) for x in linha))

# Identifica se o grafo é simples
def simples(ma):
    # Grafo simples: sem laços (ma[i][i] == 0) e sem arestas múltiplas (ma[i][j] <= 1)
    n = len(ma)
    for i in range(n):
        if ma[i][i] != 0:
            return False
        for j in range(n):
            if i != j and ma[i][j] > 1:
                return False
    return True

# Identifica se o grafo é completo
def completo(ma):
    # Grafo completo: todos os vértices conectados entre si (exceto diagonal)
    n = len(ma)
    for i in range(n):
        for j in range(n):
            if i != j and ma[i][j] == 0:
                return False
    return True

# Define as arestas e grau do vértices 
# - para não orientado
# , para orientado
def orientado(array_vertice):
    arestas = set()
    separador = None
    print("\n🔸 Informe as arestas -> Ex.: a,b ou a-b\n Use vírgula (,) para orientado ou traço (-) para não orientado\n Digite 0 para sair.")
    while True:
        entrada = input("\n🔹 ").strip()
        if entrada == "0":
            if arestas:
                break
            else:
                print("\n❗ O grafo precisa ter pelo menos uma conexão antes de finalizar.")
                continue
        partes = entrada.split()
        if not partes:
            print("\n❗ Informe pelo menos uma aresta.")
            continue
        
        if separador is None:
            if ',' in partes[0]:
                separador = ','
                regex = r'[A-Za-z0-9]+,[A-Za-z0-9]+'
            elif '-' in partes[0]:
                separador = '-'
                regex = r'[A-Za-z0-9]+-[A-Za-z0-9]+'
            else:
                print("\n❗ Informe as arestas usando vírgula ou traço. Ex.: a,b ou a-b")
                continue
        valido = True
        for parte in partes:
            if separador not in parte or not re.fullmatch(regex, parte):
                print(f"\n❗ Todas as arestas devem usar '{separador}' como separador. Exemplo: a{separador}b")
                valido = False
                break
            origem, destino = parte.split(separador)
            if origem not in array_vertice or destino not in array_vertice:
                print(f"\n❗ Vértices inválidos em '{parte}'. Vértices cadastrados: {array_vertice}")
                valido = False
                break
            arestas.add(f"{origem}{separador}{destino}")
        if valido:
            print(f"\n✅ Arestas atuais: {arestas}")
    return list(arestas)

def repetido(aresta):
    s = aresta.strip()
    tokens = re.findall(r'[A-Za-z0-9]+', s)
    if not tokens:
        print(f"aresta: {s}")
        print("tamanho: 0")
        print("sequência: não")
        print("repetido: não")
        return
    seq = tokens if len(tokens) > 1 else list(tokens[0])
    tamanho = len(seq)
    # itens com repetição consecutiva
    consec = []
    for i in range(len(seq) - 1):
        if seq[i] == seq[i + 1] and seq[i] not in consec:
            consec.append(seq[i])
    # itens repetidos com contagem
    counts = Counter(seq)
    repeated = [(k, v) for k, v in counts.items() if v > 1]

    print(f"aresta: {s}")
    print(f"tamanho: {tamanho}")
    if consec:
        print("sequência: sim -> ", ", ".join(consec))
    else:
        print("sequência: não")
    if repeated:
        print("repetido: sim -> " + ", ".join(f"{k} [{v}]" for k, v in repeated))
    else:
        print("repetido: não")