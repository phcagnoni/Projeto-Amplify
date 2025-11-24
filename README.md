# Amplify - Sistema de Grafos Musicais

Sistema de análise musical usando teoria dos grafos com integração Spotify.

---

## Sobre o Projeto

O Amplify é um sistema desenvolvido para a disciplina de Teoria dos Grafos que representa músicas, artistas e gêneros como vértices em um grafo, conectados por arestas. O projeto implementa algoritmos clássicos de grafos e utiliza o Coeficiente de Jaccard para recomendação de músicas.

### Como Funciona

```
Vértices:                    Arestas:
├─ Músicas                   ├─ Música ↔ Artista
├─ Artistas                  ├─ Música ↔ Gênero
└─ Gêneros                   └─ Artista ↔ Gênero
```

**Recomendação via Coeficiente de Jaccard:**
```
J(A,B) = |A ∩ B| / |A ∪ B|
```

---

## Funcionalidades Implementadas

### Operações Básicas do Grafo
- Inserir/remover vértices e arestas
- Carregar e salvar grafo em arquivo
- Visualizar matriz de adjacência
- Calcular grau de vértices

### Análise de Propriedades
- **i) Conexidade:** Verificação usando DFS (Busca em Profundidade)
- **l) Grau de Vértices:** Contagem de conexões na matriz
- **m) Euleriano:** Aplicação do Teorema de Euler (análise de graus ímpares)
- **n) Hamiltoniano:** Teoremas de Dirac/Ore + backtracking

### Integração Spotify
- **j) Importar Artista:** Busca via API Spotify e construção automática do grafo
- **k) Recomendar Músicas:** Sistema de recomendação baseado em Jaccard

---

## Como Usar

### Versão Console (Python)

```bash
# Executar o programa principal
python main.py

# Menu de opções disponíveis
a) Ler dados do arquivo grafo.txt
b) Gravar dados no arquivo grafo.txt
c) Inserir vértice (Manual)
d) Inserir aresta (Manual)
e) Remover vértice
f) Remover aresta
g) Mostrar conteúdo do arquivo
h) Mostrar grafo (Matriz)
i) Apresentar conexidade do grafo
j) Importar Artista do Spotify
k) Recomendar Músicas
l) Apresentar grau do vértice
m) Verificar Euleriano
n) Verificar Hamiltoniano
o) Encerrar a aplicação
```

### Configurar Spotify

Para usar a integração com Spotify:

1. Obter credenciais em https://developer.spotify.com/dashboard
2. Editar as variáveis no arquivo `main.py`:

```python
CLIENT_ID = "seu_client_id_aqui"
CLIENT_SECRET = "seu_client_secret_aqui"
```

---

## Estrutura do Grafo

### Representação

O grafo é implementado usando **Matriz de Adjacência**:
```python
adj[i][j] = peso da aresta entre vértice i e j
adj[i][j] = 0 se não há conexão
```

### Exemplo de Importação

Ao importar "Linkin Park" do Spotify:

```
Criado:
├─ 1 vértice artista: Linkin Park
├─ 4 vértices gêneros: nu metal, rap metal, rock, alternative metal
├─ 10 vértices músicas: In the End, Numb, Faint, etc.
└─ 54 arestas conectando tudo
```

Estrutura das conexões:
```
    [rock] ─┐
            ├─ [Linkin Park] ─┬─ [In the End]
[nu metal] ─┘                 ├─ [Numb]
                              └─ [Faint]
```

---

### Arquivo grafoMatriz.py

Contém a classe `TGrafoND` (Grafo Não Direcionado) com:
- Operações básicas: inserir/remover vértices e arestas
- Persistência: ler/gravar arquivo
- Visualização: matriz paginada
- Algoritmos: conexidade, euleriano, hamiltoniano
- Análise: grau de vértices, vizinhos
- Integração: importação Spotify

### Arquivo main.py

Menu interativo com 15 opções de operações sobre o grafo.

---

## Dependências

```bash
# Instalar bibliotecas necessárias
pip install spotipy python-dotenv

# Ou via requirements.txt
pip install -r requirements.txt
```

**requirements.txt:**
```
spotipy>=2.23.0
python-dotenv>=1.0.0
```

---

## Equipe

Projeto desenvolvido para a disciplina de Teoria dos Grafos - Mackenzie

- Bernardo de Souza Pereira - 10312871
- Matheus Queiroz Gregorin - 10418143
- Pedro Henrique Cagnoni Guimaraes - 10417477

---

## Referências

- CORMEN, T. et al. Algoritmos: Teoria e Prática. 3ª ed. Campus, 2012.
- SEDGEWICK, R.; WAYNE, K. Algorithms. 4ª ed. Addison-Wesley, 2011.
- Spotify Web API Documentation: https://developer.spotify.com/documentation/web-api
