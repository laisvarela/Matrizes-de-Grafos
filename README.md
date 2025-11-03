# Trabalho Acadêmico — Matrizes de Grafos

Este projeto foi desenvolvido como parte da disciplina de **Grafos** do curso de Ciência da Computação.

## Objetivos

- Permitir a entrada de dados do usuário (vértices e arestas).
- Construir e exibir a **matriz de adjacência** e a **matriz de incidência** do grafo informado.
- Identificar e informar se o grafo é **simples**, **completo** e **orientado** ou **não orientado**.

## Definições

### Grafo
Um grafo é uma estrutura matemática composta por um conjunto de vértices e um conjunto de arestas que ligam pares de vértices.

### Matriz de Adjacência
A matriz de adjacência é uma matriz quadrada que representa as conexões entre os vértices de um grafo. Cada célula indica a quantidade de arestas entre dois vértices. Em grafos não orientados, a matriz é simétrica.
Para grafo não orientado e aresta múltipla (a-b; b-a), a célula recebe valor 2. 

### Matriz de Incidência
A matriz de incidência é uma matriz que relaciona vértices e arestas. Cada linha representa um vértice e cada coluna uma aresta. Os valores indicam se o vértice está conectado à aresta (e o sentido, em grafos orientados).
Para grafo orientado, -1 representa a saída e 1 a entrada. 

### Grafo Simples
Um grafo é simples se não possui laços (arestas que ligam um vértice a ele mesmo) nem arestas múltiplas entre o mesmo par de vértices.

### Grafo Completo
Um grafo é completo se todos os vértices estão conectados entre si por uma aresta.

### Grafo Orientado / Não Orientado
- **Orientado:** as arestas possuem direção (ex: a,b).
- **Não Orientado:** as arestas não possuem direção (ex: a—b).


Este trabalho tem como finalidade aplicar conceitos teóricos de grafos na prática.
