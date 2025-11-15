from input import input_user
from grafo import orientado, desenho_ma, desenho_mi, completo, simples, repetido
from matrizes import matriz_adjacencia, matriz_incidencia

def main():
    vertices = input_user()
    arestas = orientado(vertices)
    mi = matriz_incidencia(vertices, arestas)
    ma = matriz_adjacencia(vertices, arestas)
    desenho_ma(ma, vertices)
    desenho_mi(mi, vertices, arestas)
    
    if completo(ma) is True:
        print("\n\t▫️ O grafo é completo ▫️")
    else:
        print("\n\t▪ O grafo não é completo ▪")
    
    if simples(ma) is True:
        print("\n\t▫️ O grafo é simples ▫️")
    else:
        print("\n\t▪ O grafo não é simples ▪")
        
    for a in arestas:
        string_aresta = ' '.join(arestas)
        
    repetido(string_aresta)
if __name__ == "__main__":
    main()