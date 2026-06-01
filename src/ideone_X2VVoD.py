import sys
import heapq
 
 
# ─────────────────────────────────────────────
# Dijkstra com fila de prioridade mínima
# Retorna vetor dist[] completo a partir de src
# ─────────────────────────────────────────────
 
def dijkstra(adj, src, n):
    INF = float('inf')
    dist = [INF] * (n + 1)   # índices 1..n; índice 0 não utilizado
    dist[src] = 0
    heap = [(0, src)]         # (distância acumulada, vértice)
 
    # Referências locais para melhor desempenho em Python
    heappop  = heapq.heappop
    heappush = heapq.heappush
 
    while heap:
        d, u = heappop(heap)
 
        # Entrada desatualizada no heap: ignorar (lazy deletion)
        if d > dist[u]:
            continue
 
        # Relaxamento de arestas: tenta melhorar dist[v] via u
        for v, w in adj[u]:
            nd = d + w
            if nd < dist[v]:
                dist[v] = nd
                heappush(heap, (nd, v))
 
    return dist
 
 
# ─────────────────────────────────────────────
# Leitura da entrada e execução principal
# ─────────────────────────────────────────────
 
def main():
    # Lê toda a entrada de uma vez — mais eficiente que readline em loop
    tokens = sys.stdin.buffer.read().decode().split()
    pos    = 0
 
    def rd():
        nonlocal pos
        val  = tokens[pos]
        pos += 1
        return val
 
    t      = int(rd())   # número de casos de teste
    output = []
 
    for _ in range(t):
        n = int(rd())    # número de cidades
 
        # Mapeamento nome → índice inteiro (1-indexado)
        city_to_id = {}
 
        # Lista de adjacência: adj[u] = [(v, custo), ...]
        adj = [[] for _ in range(n + 1)]
 
        # Lê as cidades e suas conexões de saída
        for i in range(1, n + 1):
            name         = rd()         # nome da cidade (string)
            city_to_id[name] = i        # registra no mapeamento
            p            = int(rd())    # número de vizinhos
 
            for _ in range(p):
                nb   = int(rd())        # índice do vizinho (1-based)
                cost = int(rd())        # custo da conexão
                adj[i].append((nb, cost))
 
        r     = int(rd())    # número de consultas
        cache = {}           # cache: city_id → vetor dist[]
 
        # Processa cada consulta
        for _ in range(r):
            src_name = rd()
            dst_name = rd()
 
            src = city_to_id[src_name]
            dst = city_to_id[dst_name]
 
            # Executa Dijkstra apenas se esta origem ainda não foi processada
            if src not in cache:
                cache[src] = dijkstra(adj, src, n)
 
            # Resposta: dist mínima da origem ao destino
            output.append(str(cache[src][dst]))
 
    # Saída única ao final — reduz chamadas de I/O
    sys.stdout.write('\n'.join(output) + '\n')
 
 
main()