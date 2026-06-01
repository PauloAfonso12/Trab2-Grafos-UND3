# SHPATH — The Shortest Path

**Plataforma:** SPOJ  
**Link:** https://www.spoj.com/problems/SHPATH/  
**Grupo:** C  
**Disciplina:** Resolução de Problemas com Grafos  
**Orientador:** Prof. Me. Ricardo Carubbi

---

## Integrantes

| Nome | Matrícula |
|------|-----------|
| *(Integrante 1)* | *(xxxxxxxx)* |
| *(Integrante 2)* | *(xxxxxxxx)* |
| *(Integrante 3)* | *(xxxxxxxx)* |

---

## Linguagem

Python 3

---

## Como executar

### Pré-requisitos

- Python 3.8 ou superior (sem dependências externas)

### Execução com arquivo de entrada

```bash
python3 src/main.py < dados/entradas_do_problema.txt
```

### Execução com entrada digitada manualmente

```bash
python3 src/main.py
```

Cole a entrada e pressione `Ctrl+D` (Linux/Mac) ou `Ctrl+Z` + Enter (Windows).

### Exemplo rápido no terminal

```bash
printf "1\n4\ngdansk\n2\n2 1\n3 3\nbydgoszcz\n3\n1 1\n3 1\n4 4\ntorun\n3\n1 3\n2 1\n4 1\nwarszawa\n2\n2 4\n3 1\n2\ngdansk warszawa\nbydgoszcz warszawa\n" | python3 src/main.py
```

Saída esperada:
```
3
2
```

---

## Modelagem do problema como grafo

### Vértices

Cada **cidade** é um vértice. O problema fornece os nomes das cidades como
strings (até 10 caracteres, letras a–z). Como o Dijkstra opera sobre índices
inteiros, é necessário um mapeamento explícito:

```
nome da cidade  →  índice inteiro (1-indexado)
    "gdansk"    →        1
  "bydgoszcz"   →        2
    "torun"     →        3
   "warszawa"   →        4
```

Este mapeamento é implementado com um **dicionário (Hash Map)**, que oferece
inserção e busca em O(1) amortizado.

### Arestas e pesos

Cada conexão direta entre cidades é uma **aresta dirigida ponderada**. O custo
é um inteiro positivo (> 0), conforme especificado no enunciado.

Representação: **lista de adjacência**  
`adj[u] = [(v₁, w₁), (v₂, w₂), ...]`

| Componente | Descrição |
|------------|-----------|
| Vértice `u` | cidade de origem (índice inteiro) |
| Vértice `v` | cidade de destino (índice inteiro) |
| Peso `w` | custo da conexão (`w > 0`) |

### Por que Dijkstra é aplicável?

Todos os pesos são **estritamente positivos** — condição necessária e suficiente
para a corretude do Dijkstra. O algoritmo garante que, ao extrair um vértice da
fila de prioridade mínima, sua distância já é definitiva (ótima).

### Tratamento das múltiplas consultas

Cada caso de teste possui até 100 consultas do tipo `cidade_origem → cidade_destino`.
Rodar Dijkstra do zero para cada consulta seria ineficiente se origens se repetirem.

**Estratégia adotada:** cache de vetores `dist[]` por cidade de origem.

```
Se origem já foi processada → reusar dist[] do cache
Se origem é nova            → rodar Dijkstra e armazenar no cache
```

Com isso, o número real de execuções do Dijkstra por caso de teste é
`min(R, n)`, onde R é o número de consultas.

---

## Algoritmo utilizado

**Dijkstra com fila de prioridade mínima (`heapq`).**

Não há variação especial: é o Dijkstra clássico de origem única para todos
os vértices, executado sob demanda por consulta (com cache).

### Passos do algoritmo

```
1. dist[src] ← 0;  dist[demais] ← ∞
2. heap ← [(0, src)]
3. Enquanto heap não vazio:
     (d, u) ← extrair mínimo do heap
     Se d > dist[u]: ignorar (entrada desatualizada — lazy deletion)
     Para cada (v, w) em adj[u]:
       se dist[u] + w < dist[v]:
         dist[v] ← dist[u] + w
         inserir (dist[v], v) no heap
4. Retornar dist[]
```

### Papel da fila de prioridade

A fila de prioridade mínima (`heapq`) garante que o vértice com **menor
distância acumulada** seja sempre processado primeiro. Isso é o que torna
o Dijkstra correto e eficiente.

A técnica de **lazy deletion** é usada em vez de `decrease-key`: ao relaxar
uma aresta, insere-se o novo par `(dist, v)` no heap sem remover a entrada
antiga. A entrada antiga é ignorada quando extraída, se `d > dist[u]`.

### Relaxamento de arestas

Para cada aresta `(u → v, w)`, o relaxamento verifica:

```
se dist[u] + w  <  dist[v]:
    dist[v] ← dist[u] + w        ← atualiza distância
    inserir (dist[v], v) no heap ← agenda processamento
```

---

## Análise de complexidade

### Por execução do Dijkstra

| Componente | Complexidade |
|------------|-------------|
| Inicialização | O(V) |
| Extrações do heap | O(E log V) |
| Inserções no heap | O(E log V) |
| **Total por execução** | **O((V + E) log V)** |

### Por caso de teste

Seja V = número de cidades, E = número de conexões, R = número de consultas,
C = número de origens distintas entre as R consultas (C ≤ R ≤ 100):

| Componente | Complexidade |
|------------|-------------|
| Construção do grafo | O(V + E) |
| Execuções do Dijkstra (com cache) | O(C × (V + E) log V) |
| Processamento das consultas | O(R) |
| **Total por caso de teste** | **O(C × (V + E) log V)** |

### Limites do problema

- V ≤ 10 000, vizinhos por cidade ≤ 10 → E ≤ 100 000
- R ≤ 100, T ≤ 10

Pior caso estimado: 100 × (110 000) × log(10 000) ≈ 154 × 10⁶ operações

**Memória dominante:** O(C × V) para o cache dos vetores dist[].

---

## Casos especiais relevantes

| Caso | Comportamento |
|------|---------------|
| Origem == destino | `dist[src] = 0` → retorna 0 diretamente |
| Mesma origem em múltiplas consultas | Cache reutiliza o vetor `dist[]` calculado anteriormente |
| Entrada com linhas em branco entre casos de teste | `split()` ignora todos os espaços em branco |
| Caminhos mínimos múltiplos | Dijkstra retorna o custo mínimo corretamente (não o caminho) |
| Nomes de cidades sensíveis a maiúsculas/minúsculas | Comparação exata de string (Python nativamente correto) |

---

## Evidência de Accepted

![Accepted](evidencias/accepted.png)

---

## Estrutura do repositório

```
T2/
├── README.md
├── src/
│   └── main.py                   ← solução completa com comentários em português
├── evidencias/
│   └── accepted.png              ← captura de tela do resultado Accepted no SPOJ
├── apresentacao/
│   └── apresentacao.pdf          ← slides da apresentação
└── dados/
    └── entradas_do_problema.txt  ← exemplos de entrada para testes locais
```
