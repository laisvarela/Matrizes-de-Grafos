import re
from grafo import orientado

# Função que define a ordem e os vértices do grafo
# retorna um set que evita duplicação de vértices 
def input_user():
    vertices = []
    while True:
        qtd = input("🔹 Informe a ordem do grafo [1 a 10]: ").strip()
        try:
            n = int(qtd)
        except ValueError:
            print("\n⚠️  Digite um número inteiro e válido.\n")
            continue

        if 1 <= n <= 10:
            print("\n✅ Quantidade válida!")
            print("\n🔸 Informe os vértices (letras e/ou números)\n")
            for i in range(n):
                while True:
                    raw_vertice = input(f'🔹 Digite o {i+1}° vértice: ').strip()
                    if not re.fullmatch(r'[A-Za-z0-9]+', raw_vertice):
                        print("\n❌ Vértice inválido! Use apenas letras e/ou números.\n")
                    elif raw_vertice in vertices:
                        print("\n❌ Vértice repetido! Informe um vértice único.\n")
                    else:
                        vertices.append(raw_vertice)
                        break
            break
        else:
            print("\n❗ Digite um número entre 1 e 10.\n")
    return vertices

