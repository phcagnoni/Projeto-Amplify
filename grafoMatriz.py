'''' 
Amplify

Nomes e RA:
Bernardo de Souza Pereira - 10312871
Matheus Queiroz Gregorin - 10418143
Pedro Henrique Cagnoni Guimaraes - 10417477

O projeto utiliza matriz de adjacência para representar grafos.
'''

import math

# Grafo Não Direcionado
class TGrafoND:
    
    TAM_MAX_DEFAULT = 0

    def __init__(self, n=TAM_MAX_DEFAULT):
        self.n = n  # Número de vértices
        self.m = 0  # Número de arestas
        self.adj = [[0.0 for i in range(n)] for j in range(n)]
        
        self.itens = {}  # {indice: "nome do item"}
        self.itens_reverso = {}  # {"nome do item": indice}
        self.vertices_por_tipo = {
            "musica": set(),
            "artista": set(),
            "genero": set(),
            "desconhecido": set()
        }
        self.tipo_grafo = 0  # Tipo padrão do grafo

    def insereA(self, v, w, peso=1.0):
        """Insere uma aresta no Grafo não-dirigido com peso"""
        if v < 0 or v >= self.n or w < 0 or w >= self.n:
            raise IndexError("Vértice inválido.")
        if self.adj[v][w] == 0:  # Se a aresta não existe
            self.adj[v][w] = float(peso)
            self.adj[w][v] = float(peso)  # Insere aresta nas duas direções
            self.m += 1  # Atualiza qtd arestas

    def insereV(self, nome_vertice, tipo_vertice = "desconhecido"):
        """Insere um vértice no grafo"""

        if nome_vertice in self.itens_reverso:
            print(f" Vértice '{nome_vertice}' já existe no índice.")
            return self.itens_reverso[nome_vertice]
        
        novo_vertice = self.n

        # Cria nova matriz expandida
        nova_adj = [[0.0 for _ in range(self.n + 1)] for _ in range(self.n + 1)]

        # Copia dados da matriz antiga
        for i in range(self.n):
            for j in range(self.n):
                nova_adj[i][j] = self.adj[i][j]
        
        # Atualiza estruturas
        self.adj = nova_adj     
        self.n += 1

        # Adiciona o novo vértice
        self.itens[novo_vertice] = {"nome": nome_vertice, "tipo": tipo_vertice}
        self.itens_reverso[nome_vertice] = novo_vertice

        if tipo_vertice not in self.vertices_por_tipo:
            self.vertices_por_tipo[tipo_vertice] = set()
        self.vertices_por_tipo[tipo_vertice].add(novo_vertice)

        print(f" Vértice {novo_vertice} '{nome_vertice}' ({tipo_vertice}) inserido com sucesso!")
        return novo_vertice
        
    def gravar_grafo_arquivo(self, caminho_arquivo="Grafo.txt"):
        """Grava o grafo completo no arquivo sem peso e com tipos"""
        try:
            with open(caminho_arquivo, 'w', encoding='utf-8') as f:
                # Escreve tipo do grafo
                tipo = getattr(self, 'tipo_grafo', 0)
                f.write(f"{tipo}\n")
                
                # Escreve número de vértices
                f.write(f"{self.n}\n")
                
                # Escreve vértices nomeados
                for vertice_id in sorted(self.itens.keys()):
                    info = self.itens[vertice_id]
                    nome = info.get("nome", "")
                    tipo = info.get("tipo", "desconhecido")
                    f.write(f'{vertice_id} "{nome}" "{tipo}"\n')
                
                # Conta e escreve arestas
                arestas = []
                for i in range(self.n):
                    for j in range(i + 1, self.n):
                        if self.adj[i][j] > 0:
                            arestas.append((i, j))
                
                # Escreve número total de entradas de arestas (bidirecionais)
                f.write(f"{len(arestas) * 2}\n")
                
                # Escreve arestas (ambas direções)
                for i, j in arestas:
                    f.write(f"{i} {j}\n")
                    f.write(f"{j} {i}\n")
            
            print(f" Grafo gravado no arquivo {caminho_arquivo}")
            return True
            
        except Exception as e:
            print(f" Erro ao gravar arquivo: {e}")
            return False

    def removeA(self, v, w):
        """Remove uma aresta v-w do Grafo não-dirigido"""
        if v < 0 or v >= self.n or w < 0 or w >= self.n:
            raise IndexError("Aresta inválida.")
        if self.adj[v][w] > 0:  # testa se temos a aresta
            self.adj[v][w] = 0.0
            self.adj[w][v] = 0.0  # Remove também a aresta inversa
            print(f"Aresta entre os vértices {v} e {w} removida com sucesso.")
            self.m -= 1  # atualiza qtd arestas
        else:
            print(f"Aresta entre os vértices {v} e {w} não pôde ser removida.")

    def removeV(self, v):

        """Remove um vértice do grafo"""
        if v < 0 or v >= self.n:
            raise IndexError("Vértice inválido.")

        info_removida = self.itens.get(v)
        if not info_removida:
            print(" Erro: Informações do vértice não encontradas.")
            return
            
        vertice_removido = info_removida["nome"]

        arestas_removidas = sum(1 for i in range(self.n) if self.adj[v][i] > 0)
        self.m -= arestas_removidas

        nova_matriz = [[0.0 for _ in range(self.n - 1)] for _ in range(self.n - 1)]

        for i in range(self.n):
            if i == v:
                continue
            new_i = i if i < v else i - 1

            for j in range(self.n):
                if j == v:
                    continue
                new_j = j if j < v else j - 1
                nova_matriz[new_i][new_j] = self.adj[i][j]

        del self.itens[v]
        del self.itens_reverso[vertice_removido]

        novo_itens = {}
        novo_itens_reverso = {}

        novo_vertices_por_tipo = {tipo: set() for tipo in self.vertices_por_tipo}

        for old_id, info in self.itens.items():
            new_id = old_id if old_id < v else old_id - 1
            
            nome = info["nome"]
            tipo = info["tipo"]
            
            novo_itens[new_id] = info # info já é {"nome": nome, "tipo": tipo}
            novo_itens_reverso[nome] = new_id
            novo_vertices_por_tipo[tipo].add(new_id)

        self.adj = nova_matriz
        self.itens = novo_itens
        self.itens_reverso = novo_itens_reverso
        self.vertices_por_tipo = novo_vertices_por_tipo
        self.n -= 1

        print(f"Vértice {v} ({vertice_removido}) removido com sucesso.")

    def e_completo(self):
        """Verifica se o Grafo não-dirigido é completo"""
        for i in range(self.n):
            for j in range(self.n):
                if i != j and self.adj[i][j] == 0:  # Se falta uma aresta entre vértices diferentes
                    return False
        return True
    
    def arquivo_para_matriz_adjacencia(self, caminho):
        # Dicionário para mapear nomes dos itens para índices
        self.itens = {}  # {indice: "nome do item"}
        self.itens_reverso = {}  # {"nome do item": indice}
        
        with open(caminho, "r", encoding="utf-8") as f:
            linhas = [l.strip() for l in f if l.strip()]

        if len(linhas) < 3:
            raise ValueError("Arquivo inválido: muito poucas linhas")

        # Lê o tipo do grafo (primeira linha)
        tipo_grafo = int(linhas[0])
        
        # Lê o número de vértices (segunda linha)
        num_vertices = int(linhas[1])
        
        # Ajusta o tamanho do grafo
        self.n = num_vertices
        self.adj = [[0.0 for _ in range(self.n)] for _ in range(self.n)]
        self.m = 0
        
        linha_atual = 2
        
        # Lê as definições dos vértices (linhas com aspas)
        while linha_atual < len(linhas) and '"' in linhas[linha_atual]:
            linha = linhas[linha_atual]
            partes = linha.split('"')
            
            if len(partes) >= 4:
                numero_parte = partes[0].strip()
                if numero_parte.isdigit():
                    vertice = int(numero_parte)
                    nome_item = partes[1].strip()
                    tipo_item = partes[3].strip()
                    
                    self.itens[vertice] = {"nome": nome_item, "tipo": tipo_item}
                    self.itens_reverso[nome_item] = vertice

                    if tipo_item not in self.vertices_por_tipo:
                        self.vertices_por_tipo[tipo_item] = set()
                    self.vertices_por_tipo[tipo_item].add(vertice)
            
            linha_atual += 1
        
        # Verifica se existe uma linha com o número de arestas
        num_arestas = None
        if linha_atual < len(linhas):
            try:
                # Tenta interpretar como número de arestas
                possivel_num_arestas = int(linhas[linha_atual])
                # Se for um número isolado, provavelmente é o número de arestas
                if linha_atual + 1 < len(linhas):
                    proxima_linha = linhas[linha_atual + 1].split()
                    if len(proxima_linha) >= 2 and proxima_linha[0].isdigit() and proxima_linha[1].isdigit():
                        num_arestas = possivel_num_arestas
                        linha_atual += 1
            except ValueError:
                pass
        
        # Lê as arestas
        arestas_lidas = 0
        while linha_atual < len(linhas):
            linha = linhas[linha_atual]
            partes = linha.split()
            
            if len(partes) >= 2 and partes[0].isdigit() and partes[1].isdigit():
                v = int(partes[0])
                w = int(partes[1])
                peso = float(partes[2]) if len(partes) >= 3 else 1.0
                
                # Verifica se os vértices são válidos
                if 0 <= v < self.n and 0 <= w < self.n:
                    # Só insere se a aresta ainda não existe (evita duplicatas)
                    if self.adj[v][w] == 0:
                        self.insereA(v, w, peso)
                        arestas_lidas += 1
            
            linha_atual += 1
        
        # Relatório
        print(f"Grafo carregado:")
        print(f"  - Tipo do grafo: {tipo_grafo} ({'não orientado' if tipo_grafo < 4 else 'orientado'})")
        if tipo_grafo in [1, 3, 5, 7]:
            print(f"    (com peso nos vértices)")
        if tipo_grafo in [2, 3, 6, 7]:
            print(f"    (com peso nas arestas)")
        print(f"  - Total de vértices: {self.n}")
        print(f"  - Arestas únicas inseridas: {self.m}")
        if num_arestas:
            print(f"  - Número de arestas declarado no arquivo: {num_arestas}")
            print(f"  - Arestas processadas do arquivo: {arestas_lidas}")
        
        # Armazena o tipo do grafo para uso posterior
        self.tipo_grafo = tipo_grafo

    def get_nome_item(self, vertice):
        #Retorna o nome do item associado ao vértice
        info = self.itens.get(vertice, {})
        return info.get("nome", f"V{vertice}")

    def show_matriz_paginada(self, cols_por_pagina=20):
        # Exibe a matriz de adjacência em formato de paginas

        if self.n == 0:
            print("\nO grafo está vazio.")
            return

        LARGURA_CELULA = 5
        LARGURA_ROTULO_LINHA = 25

        num_paginas = math.ceil(self.n / cols_por_pagina)

        for pagina_atual in range(num_paginas):
            inicio_col = pagina_atual * cols_por_pagina
            fim_col = min(inicio_col + cols_por_pagina, self.n)

            print("\n" + "=" * 80)
            print(f" Matriz de adjacência - página  {pagina_atual + 1} de {num_paginas}")
            print(f" (Exibindo colunas de {inicio_col} a {fim_col - 1})")
            print("=" * 80)

            # Imprime os números das colunas no topo
            print(f"{'':<{LARGURA_ROTULO_LINHA}}", end="")
            for j in range(inicio_col, fim_col):
                # Centraliza o número da coluna no espaço da célula
                print(f"{str(j):^{LARGURA_CELULA}}", end="")
            print() 
            
            linha_separadora = "-" * (LARGURA_ROTULO_LINHA + (fim_col - inicio_col) * LARGURA_CELULA)
            print(linha_separadora)

            # Imprime as Linhas da Matriz
            for i in range(self.n):
                rotulo_completo = f"{i}: {self.get_nome_item(i)}"
                if len(rotulo_completo) > LARGURA_ROTULO_LINHA - 1:
                    rotulo = rotulo_completo[:LARGURA_ROTULO_LINHA - 4] + "..."
                else:
                    rotulo = rotulo_completo
                
                # Imprime o rótulo da linha, alinhado à esquerda
                print(f"{rotulo:<{LARGURA_ROTULO_LINHA}}", end="")

                # Imprime os valores das células daquela linha para a página atual
                for j in range(inicio_col, fim_col):
                    valor = int(self.adj[i][j])
                    # Centraliza o valor da célula no espaço definido
                    print(f"{str(valor):^{LARGURA_CELULA}}", end="")
                print()

            print(linha_separadora)

            # --- Controle de Navegação ---
            if pagina_atual < num_paginas - 1:
                try:
                    # Condicional para continuar impressao ou parar
                    escolha = input("--> Pressione Enter para a próxima página ou digite 's' para sair: ").lower()
                    if escolha == 's':
                        print("Retornando ao menu...")
                        break
                except KeyboardInterrupt:
                    print("\nOperação cancelada. Retornando ao menu...")
                    break
            else:
                print("Fim da visualização da matriz.")
                input("--> Pressione Enter para voltar ao menu principal.")
    
    def mostrar_conteudo_arquivo(self, caminho_arquivo="Grafo.txt"):
        """Mostra o conteúdo do arquivo Grafo.txt de forma visualmente atraente"""
        try:
            with open(caminho_arquivo, 'r', encoding='utf-8') as f:
                linhas = [linha.strip() for linha in f if linha.strip()]
            
            if len(linhas) < 3:
                print(" Arquivo inválido ou vazio.")
                return
            
            print("\n" + "="*70)
            print("         CONTEÚDO DO ARQUIVO GRAFO.TXT")
            print("="*70)
            
            # 1. TIPO DO GRAFO
            tipo_grafo = int(linhas[0])
            tipos_desc = {
                0: "Não orientado sem peso",
                1: "Não orientado com peso no vértice", 
                2: "Não orientado com peso na aresta",
                3: "Não orientado com peso nos vértices e arestas",
                4: "Orientado sem peso",
                5: "Orientado com peso no vértice",
                6: "Orientado com peso na aresta", 
                7: "Orientado com peso nos vértices e arestas"
            }
            
            print(f"\n  TIPO DO GRAFO:")
            print(f"   Código: {tipo_grafo}")
            print(f"   Descrição: {tipos_desc.get(tipo_grafo, 'Tipo desconhecido')}")
            
            # 2. NÚMERO DE VÉRTICES
            num_vertices = int(linhas[1])
            print(f"\n ESTATÍSTICAS:")
            print(f"   Total de vértices: {num_vertices}")
            
            # 3. VÉRTICES NOMEADOS
            linha_atual = 2
            vertices_nomeados = {}
            
            while linha_atual < len(linhas) and '"' in linhas[linha_atual]:
                linha = linhas[linha_atual]
                partes = linha.split('"')
                
                if len(partes) >= 2:
                    numero_parte = partes[0].strip()
                    if numero_parte.isdigit():
                        vertice = int(numero_parte)
                        nome = partes[1].strip()
                        vertices_nomeados[vertice] = nome
                
                linha_atual += 1
            
            print(f"   Vértices nomeados: {len(vertices_nomeados)}")
            
            # 4. NÚMERO DE ARESTAS  
            num_arestas_arquivo = None
            if linha_atual < len(linhas):
                try:
                    possivel_num_arestas = int(linhas[linha_atual])
                    # Verifica se a próxima linha contém uma aresta
                    if linha_atual + 1 < len(linhas):
                        proxima_linha = linhas[linha_atual + 1].split()
                        if len(proxima_linha) >= 2 and proxima_linha[0].isdigit() and proxima_linha[1].isdigit():
                            num_arestas_arquivo = possivel_num_arestas
                            linha_atual += 1
                except ValueError:
                    pass
            
            if num_arestas_arquivo:
                print(f"   Entradas de arestas no arquivo: {num_arestas_arquivo}")
                print(f"   Arestas únicas estimadas: {num_arestas_arquivo // 2}")
            
            
            # 6. ARESTAS (CONEXÕES)
            arestas_brutas = []
            while linha_atual < len(linhas):
                linha = linhas[linha_atual]
                partes = linha.split()
                
                if len(partes) >= 2 and partes[0].isdigit() and partes[1].isdigit():
                    v1 = int(partes[0])
                    v2 = int(partes[1])
                    peso = partes[2] if len(partes) >= 3 else "1.0"
                    arestas_brutas.append((v1, v2, peso))
                
                linha_atual += 1
            
            # Remove duplicatas
            arestas_unicas = []
            arestas_vistas = set()
            
            for v1, v2, peso in arestas_brutas:
                # (a,b) é igual a (b,a)
                aresta = tuple(sorted([v1, v2]))
                if aresta not in arestas_vistas:
                    arestas_vistas.add(aresta)
                    arestas_unicas.append((v1, v2, peso))
            
            print(f"\n CONEXÕES:")
            if arestas_unicas:
                print("   Formato: Vértice1 ↔ Vértice2")
                print("   " + "-" * 50)
                
                for idx, (v1, v2, peso) in enumerate(arestas_unicas[:100]):
                    nome1 = vertices_nomeados.get(v1, f"V{v1}")
                    nome2 = vertices_nomeados.get(v2, f"V{v2}")
                    
                    # Trunca nomes longos
                    nome1 = nome1[:20] + "..." if len(nome1) > 20 else nome1
                    nome2 = nome2[:20] + "..." if len(nome2) > 20 else nome2
                    
                    print(f"   {v1:3d} ({nome1}) ↔ {v2:3d} ({nome2})")
                
            else:
                print("   Nenhuma conexão encontrada no arquivo.")
            
            # 7. RESUMO FINAL
            print(f"\n RESUMO:")
            print(f"   • Tipo: {tipos_desc.get(tipo_grafo, 'Desconhecido')}")
            print(f"   • Vértices totais: {num_vertices}")
            print(f"   • Vértices nomeados: {len(vertices_nomeados)}")
            print(f"   • Conexões únicas: {len(arestas_unicas)}")
            print(f"   • Tamanho do arquivo: {len(linhas)} linhas")
            
            print("="*70)
            
        except FileNotFoundError:
            print(f" Arquivo '{caminho_arquivo}' não encontrado.")
        except Exception as e:
            print(f" Erro ao ler arquivo: {e}")

    def mostrar_conexoes_detalhadas(self, caminho_arquivo="Grafo.txt", limite=20):
        """Mostra conexões do arquivo de forma mais detalhada"""
        try:
            with open(caminho_arquivo, 'r', encoding='utf-8') as f:
                linhas = [linha.strip() for linha in f if linha.strip()]
            
            print("\n" + "="*80)
            print("            CONEXÕES DETALHADAS DO ARQUIVO")
            print("="*80)
            
            # Carrega vértices nomeados
            vertices_nomeados = {}
            linha_atual = 2
            
            while linha_atual < len(linhas) and '"' in linhas[linha_atual]:
                linha = linhas[linha_atual]
                partes = linha.split('"')
                
                if len(partes) >= 2:
                    numero_parte = partes[0].strip()
                    if numero_parte.isdigit():
                        vertice = int(numero_parte)
                        nome = partes[1].strip()
                        vertices_nomeados[vertice] = nome
                
                linha_atual += 1
            
            # Pula linha do número de arestas se existir
            if linha_atual < len(linhas):
                try:
                    int(linhas[linha_atual])
                    linha_atual += 1
                except ValueError:
                    pass
            
            # Carrega e organiza conexões
            conexoes_por_vertice = {}
            
            while linha_atual < len(linhas):
                linha = linhas[linha_atual]
                partes = linha.split()
                
                if len(partes) >= 2 and partes[0].isdigit() and partes[1].isdigit():
                    v1 = int(partes[0])
                    v2 = int(partes[1])
                    
                    if v1 not in conexoes_por_vertice:
                        conexoes_por_vertice[v1] = []
                    conexoes_por_vertice[v1].append(v2)
                
                linha_atual += 1
            
            # Mostra conexões organizadas
            vertices_mostrados = 0
            for vertice in sorted(conexoes_por_vertice.keys()):
                if vertices_mostrados >= limite:
                    print(f"\n... (mais {len(conexoes_por_vertice) - limite} vértices com conexões)")
                    break
                
                nome_origem = vertices_nomeados.get(vertice, f"Vértice {vertice}")
                conexoes = sorted(set(conexoes_por_vertice[vertice]))  # Remove duplicatas
                
                print(f"\n {vertice:3d}: {nome_origem}")
                print(f"    Conectado a {len(conexoes)} vértice(s):")
                
                for idx, destino in enumerate(conexoes[:10]):  # Máximo 10 conexões por vértice
                    nome_destino = vertices_nomeados.get(destino, f"V{destino}")
                    print(f"      → {destino:3d}: {nome_destino}")
                
                if len(conexoes) > 10:
                    print(f"      → ... (mais {len(conexoes) - 10} conexões)")
                
                vertices_mostrados += 1
            
            total_conexoes = sum(len(set(conexoes)) for conexoes in conexoes_por_vertice.values())
            print(f"\n Total de conexões no arquivo: {total_conexoes}")
            print(f" Estimativa de arestas únicas: {total_conexoes // 2}")
            
        except FileNotFoundError:
            print(f" Arquivo '{caminho_arquivo}' não encontrado.")
        except Exception as e:
            print(f" Erro ao processar arquivo: {e}")


    def conexidade(self):
        """
        Verifica se o grafo é conexo usando Busca em Profundidade (DFS).
        Esta versão é mais robusta e corrige o bug do vértice isolado.
        Retorna 0 se for conexo, 1 se for desconexo.
        """
        # Um grafo com 0 ou 1 vértice é, por definição, conexo.
        if self.n == 0: # Grafo com 0 vértices é desconexo
            return 1
        if self.n == 1: # Grafo com 1 vértice é conexo
            return 0

        visitado = [False] * self.n

        def dfs(v):
            visitado[v] = True
            for w in range(self.n):
                if self.adj[v][w] > 0 and not visitado[w]:
                    dfs(w)

        # Inicia a busca a partir do primeiro vértice.
        dfs(0)

        # se todos os vértices foram visitados após uma única busca a partir de um ponto.
        if all(visitado):
            return 0  # Conexo
        else:

            return 1  # Desconexo
        
    def obter_vizinhos(self, v):
        # Retorna um set de IDs dos vizinhos do vértice v
        if v < 0 or v >= self.n:
            raise IndexError("Vértice inválido")
        vizinhos = set()
        for j in range (self.n):
            if self.adj[v][j] > 0:
                vizinhos.add(j)
        return vizinhos
    
    def grau_vertice(self, v):
        #Retorna o grau do vértice v
        if v < 0 or v >= self.n:
            raise IndexError("Vértice inválido")
        grau = 0
        for j in range(self.n):
            if self.adj[v][j] > 0:
                grau += 1
        return grau


    def verificar_euleriano(self):
        
        if self.conexidade() == 1:
            return "Desconexo - Não é Euleriano"   
            
        vertices_grau_impar = []
        
        for v in range(self.n):
            grau = self.grau_vertice(v)
            if grau % 2 != 0:
                vertices_grau_impar.append(v)









    def verificar_euleriano(self):
       
        # Verifica se o grafo é conexo
        if self.conexidade() == 1:
            return "desconexo"
        
        # Conta vértices com grau ímpar
        vertices_grau_impar = []
        
        for v in range(self.n):
            # Calcula o grau do vértice v
            grau = sum(1 for w in range(self.n) if self.adj[v][w] > 0)
            
            if grau % 2 != 0:  # Grau ímpar
                vertices_grau_impar.append(v)
        
        # Análise do resultado
        num_impares = len(vertices_grau_impar)
        
        if num_impares == 0:
            return "circuito"  # Todos os vértices têm grau par
        elif num_impares == 2:
            return "percurso"  # Exatamente 2 vértices têm grau ímpar
        else:
            return "nenhum"  # Mais de 2 vértices com grau ímpar

    def mostrar_analise_euleriano(self):
        """Mostra uma análise detalhada sobre a propriedade euleriana do grafo"""
        print("\n" + "=" * 70)
        print("         ANÁLISE DE PERCURSO/CIRCUITO EULERIANO")
        print("=" * 70)
        
        # Verifica conexidade primeiro
        if self.conexidade() == 1:
            print("\n STATUS: O grafo é DESCONEXO")
            print("\n Um grafo desconexo não pode ter percurso euleriano.")
            print(" Todos os vértices devem estar conectados.")
            print("=" * 70)
            return
        
        print("\n STATUS: O grafo é CONEXO ✓")
        
        # Calcula graus e identifica vértices com grau ímpar
        vertices_grau_impar = []
        info_graus = []
        
        for v in range(self.n):
            grau = sum(1 for w in range(self.n) if self.adj[v][w] > 0)
            nome = self.get_nome_item(v)
            info_graus.append((v, nome, grau))
            
            if grau % 2 != 0:
                vertices_grau_impar.append((v, nome, grau))
        
        # Mostra estatísticas de graus
        print(f"\n ESTATÍSTICAS:")
        print(f"   Total de vértices: {self.n}")
        print(f"   Total de arestas: {self.m}")
        print(f"   Vértices com grau ímpar: {len(vertices_grau_impar)}")
        
        # Mostra vértices com grau ímpar (se houver)
        if vertices_grau_impar:
            print(f"\n VÉRTICES COM GRAU ÍMPAR:")
            for v, nome, grau in vertices_grau_impar[:10]:  # Limita a 10
                print(f"   • Vértice {v} ({nome}): grau {grau}")
            
            if len(vertices_grau_impar) > 10:
                print(f"   ... e mais {len(vertices_grau_impar) - 10} vértices")
        
        # Verifica e exibe o resultado
        resultado = self.verificar_euleriano()
        
        print(f"\n RESULTADO:")
        print("   " + "-" * 66)
        
        if resultado == "circuito":
            print("   ✓ O grafo possui um CIRCUITO EULERIANO")
            print("\n   Explicação:")
            print("   • Todos os vértices têm grau PAR")
            print("   • É possível percorrer todas as arestas exatamente uma vez")
            print("   • O percurso termina no mesmo vértice onde começou")
            
        elif resultado == "percurso":
            print("   ✓ O grafo possui um PERCURSO EULERIANO (mas não circuito)")
            print("\n   Explicação:")
            print("   • Exatamente 2 vértices têm grau ÍMPAR")
            print("   • É possível percorrer todas as arestas exatamente uma vez")
            print("   • O percurso deve começar em um vértice ímpar e")
            print("     terminar no outro vértice ímpar")
            
            if len(vertices_grau_impar) == 2:
                v1, nome1, grau1 = vertices_grau_impar[0]
                v2, nome2, grau2 = vertices_grau_impar[1]
                print(f"\n   Pontos inicial/final possíveis:")
                print(f"   • Vértice {v1} ({nome1})")
                print(f"   • Vértice {v2} ({nome2})")
        
        else:  # "nenhum"
            print("   ✗ O grafo NÃO possui percurso euleriano")
            print("\n   Explicação:")
            print(f"   • O grafo tem {len(vertices_grau_impar)} vértices com grau ímpar")
            print("   • Para ter percurso euleriano, deve ter 0 ou 2 vértices ímpares")
            print("   • Não é possível percorrer todas as arestas apenas uma vez")
        
        print("   " + "-" * 66)
        
        # Informação educativa
        print(f"\n TEOREMA DE EULER:")
        print("   • Circuito euleriano: todos os vértices têm grau PAR")
        print("   • Percurso euleriano: exatamente 2 vértices têm grau ÍMPAR")
        print("   • Sem percurso: mais de 2 vértices com grau ímpar")
        
        print("=" * 70)

    def verificar_hamiltoniano(self):
        # Verifica se o grafo é conexo
        if self.conexidade() == 1:
            return ("desconexo", [])
        
            # Se o grafo tem poucos vértices, verifica trivialmente
            if self.n == 0:
                return ("nenhum", [])
            if self.n == 1:
                return ("ciclo", [0])
            if self.n == 2:
                # Verifica se há aresta entre os dois vértices
                if self.adj[0][1] > 0:
                    return ("caminho", [0, 1])
                else:
                    return ("nenhum", [])
        
        # Para grafos maiores, usa backtracking
        def backtrack(caminho, visitados):
            """Função auxiliar para busca em profundidade com backtracking"""
            # Se visitou todos os vértices
            if len(caminho) == self.n:
                # Verifica se forma um ciclo (última aresta conecta ao início)
                if self.adj[caminho[-1]][caminho[0]] > 0:
                    return ("ciclo", caminho[:])
                else:
                    return ("caminho", caminho[:])
            
            # Tenta adicionar cada vértice não visitado
            vertice_atual = caminho[-1]
            for proximo in range(self.n):
                # Se há aresta e o vértice não foi visitado
                if self.adj[vertice_atual][proximo] > 0 and proximo not in visitados:
                    # Adiciona ao caminho
                    caminho.append(proximo)
                    visitados.add(proximo)
                    
                    # Recursão
                    resultado = backtrack(caminho, visitados)
                    if resultado[0] != "nenhum":
                        return resultado
                    
                    # Backtrack (remove da tentativa)
                    caminho.pop()
                    visitados.remove(proximo)
            
            return ("nenhum", [])
        
        # Tenta começar de cada vértice
        melhor_resultado = ("nenhum", [])
        
        for vertice_inicial in range(self.n):
            caminho = [vertice_inicial]
            visitados = {vertice_inicial}
            
            resultado = backtrack(caminho, visitados)
            
            # Se encontrou um ciclo, retorna imediatamente
            if resultado[0] == "ciclo":
                return resultado
            
            # Se encontrou um caminho, guarda mas continua procurando ciclo
            if resultado[0] == "caminho":
                melhor_resultado = resultado
        
        return melhor_resultado

    def verificar_hamiltoniano_dirac(self):
        
        if self.n < 3:
            return (False, 0, self.n)
        
        grau_minimo = self.n
        
        for v in range(self.n):
            grau = sum(1 for w in range(self.n) if self.adj[v][w] > 0)
            grau_minimo = min(grau_minimo, grau)
        
        # Teorema de Dirac: grau mínimo ≥ n/2
        tem_certeza = grau_minimo >= self.n / 2
        
        return (tem_certeza, grau_minimo, self.n)

    def verificar_hamiltoniano_ore(self):
        
            if self.n < 3:
                return (False, [])
            
            # Calcula graus de todos os vértices
            graus = []
            for v in range(self.n):
                grau = sum(1 for w in range(self.n) if self.adj[v][w] > 0)
                graus.append(grau)
            
            violacoes = []
            
            # Verifica todos os pares de vértices não adjacentes
            for u in range(self.n):
                for v in range(u + 1, self.n):
                    # Se não são adjacentes
                    if self.adj[u][v] == 0:
                        soma_graus = graus[u] + graus[v]
                        if soma_graus < self.n:
                            violacoes.append((u, v, graus[u], graus[v], soma_graus))
            
            tem_certeza = len(violacoes) == 0
            
            return (tem_certeza, violacoes)

    def mostrar_analise_hamiltoniano(self):
        """Mostra uma análise detalhada sobre a propriedade hamiltoniana do grafo"""
        print("\n" + "=" * 70)
        print("         ANÁLISE DE CICLO/CAMINHO HAMILTONIANO")
        print("=" * 70)
        
        # Verifica se o grafo está vazio
        if self.n == 0:
            print("\n O grafo está vazio.")
            print("=" * 70)
            return
        
        # Verifica conexidade primeiro
        if self.conexidade() == 1:
            print("\n ✗ STATUS: O grafo é DESCONEXO")
            print("\n Um grafo desconexo não pode ter ciclo/caminho hamiltoniano.")
            print(" Todos os vértices devem estar conectados.")
            print("=" * 70)
            return
        
        print("\n ✓ STATUS: O grafo é CONEXO")
        
        # Estatísticas básicas
        print(f"\n ESTATÍSTICAS:")
        print(f"   Total de vértices: {self.n}")
        print(f"   Total de arestas: {self.m}")
        
        # Calcula graus
        graus = []
        for v in range(self.n):
            grau = sum(1 for w in range(self.n) if self.adj[v][w] > 0)
            graus.append(grau)
        
        grau_minimo = min(graus)
        grau_maximo = max(graus)
        grau_medio = sum(graus) / len(graus) if graus else 0
        
        print(f"   Grau mínimo: {grau_minimo}")
        print(f"   Grau médio: {grau_medio:.2f}")
        print(f"   Grau máximo: {grau_maximo}")
        
        # Aplica Teoremas (condições suficientes)
        print(f"\n TEOREMAS (Condições Suficientes):")
        print("   " + "-" * 66)
        
        # Teorema de Dirac
        tem_dirac, grau_min, n = self.verificar_hamiltoniano_dirac()
        if tem_dirac:
            print(f"   ✓ TEOREMA DE DIRAC satisfeito!")
            print(f"     Grau mínimo ({grau_min}) ≥ n/2 ({n/2:.1f})")
            print(f"     → O grafo CERTAMENTE possui ciclo hamiltoniano")
        else:
            print(f"   ✗ Teorema de Dirac não aplicável")
            print(f"     Grau mínimo ({grau_min}) < n/2 ({n/2:.1f})")
        
        # Teorema de Ore
        tem_ore, violacoes = self.verificar_hamiltoniano_ore()
        if tem_ore:
            print(f"\n   ✓ TEOREMA DE ORE satisfeito!")
            print(f"     Para todo par não adjacente: grau(u) + grau(v) ≥ n")
            print(f"     → O grafo CERTAMENTE possui ciclo hamiltoniano")
        else:
            print(f"\n   ✗ Teorema de Ore não aplicável")
            if violacoes:
                print(f"     Encontradas {len(violacoes)} violação(ões)")
                if len(violacoes) <= 3:
                    for u, v, gu, gv, soma in violacoes:
                        nome_u = self.get_nome_item(u)
                        nome_v = self.get_nome_item(v)
                        print(f"     • Vértices {u}({nome_u}) e {v}({nome_v}):")
                        print(f"       grau({u}) + grau({v}) = {gu} + {gv} = {soma} < {self.n}")
        
        print("   " + "-" * 66)
        
        # Se os teoremas não garantem, faz busca exaustiva (com limite)
        if not tem_dirac and not tem_ore:
            if self.n <= 15:  # Limite para busca exaustiva
                print(f"\n BUSCA EXAUSTIVA:")
                print("   (Procurando ciclo/caminho hamiltoniano...)")
                
                tipo, caminho = self.verificar_hamiltoniano()
                
                print(f"\n RESULTADO:")
                print("   " + "-" * 66)
                
                if tipo == "ciclo":
                    print("   ✓ O grafo possui um CICLO HAMILTONIANO!")
                    print("\n   Explicação:")
                    print("   • Existe um caminho que visita todos os vértices")
                    print("   • O caminho retorna ao vértice inicial")
                    print(f"\n   Exemplo de ciclo encontrado ({len(caminho)} vértices):")
                    
                    # Mostra o ciclo (limita a exibição)
                    if len(caminho) <= 10:
                        ciclo_str = " → ".join([f"{v}({self.get_nome_item(v)[:15]})" for v in caminho])
                        ciclo_str += f" → {caminho[0]}({self.get_nome_item(caminho[0])[:15]})"
                        print(f"   {ciclo_str}")
                    else:
                        # Mostra apenas início e fim
                        inicio = " → ".join([f"{v}({self.get_nome_item(v)[:15]})" for v in caminho[:3]])
                        fim = " → ".join([f"{v}({self.get_nome_item(v)[:15]})" for v in caminho[-3:]])
                        print(f"   {inicio} → ... → {fim} → {caminho[0]}")
                
                elif tipo == "caminho":
                    print("   ≈ O grafo possui um CAMINHO HAMILTONIANO")
                    print("     (mas não um ciclo)")
                    print("\n   Explicação:")
                    print("   • Existe um caminho que visita todos os vértices")
                    print("   • Mas não retorna ao vértice inicial")
                    print(f"\n   Exemplo de caminho encontrado ({len(caminho)} vértices):")
                    
                    # Mostra o caminho (limita a exibição)
                    if len(caminho) <= 10:
                        caminho_str = " → ".join([f"{v}({self.get_nome_item(v)[:15]})" for v in caminho])
                        print(f"   {caminho_str}")
                    else:
                        inicio = " → ".join([f"{v}({self.get_nome_item(v)[:15]})" for v in caminho[:3]])
                        fim = " → ".join([f"{v}({self.get_nome_item(v)[:15]})" for v in caminho[-3:]])
                        print(f"   {inicio} → ... → {fim}")
                
                else:  # "nenhum"
                    print("   ✗ O grafo NÃO possui caminho hamiltoniano")
                    print("\n   Explicação:")
                    print("   • Não existe caminho que visite todos os vértices")
                    print("   • Busca exaustiva não encontrou solução")
                
                print("   " + "-" * 66)
            else:
                print(f"\n BUSCA EXAUSTIVA:")
                print(f"   ⚠ Grafo muito grande ({self.n} vértices)")
                print(f"   A busca exaustiva pode demorar muito tempo.")
                print(f"   Teoremas inconclusivos para este grafo.")
                print(f"\n   Use os teoremas acima como indicativo, ou")
                print(f"   reduza o tamanho do grafo para busca exata.")
        else:
            print(f"\n CONCLUSÃO:")
            print("   Pelos teoremas acima, o grafo POSSUI ciclo hamiltoniano!")
        
        # Informação educativa
        print(f"\n CONCEITOS:")
        print("   • Ciclo Hamiltoniano: caminho que visita todos os vértices")
        print("     exatamente uma vez e retorna ao início")
        print("   • Caminho Hamiltoniano: visita todos os vértices uma vez")
        print("     mas não necessariamente retorna ao início")
        print("   • Problema NP-Completo: não há algoritmo eficiente conhecido")
        print("     para todos os casos")
        
        print("=" * 70)

# Fim da classe TGrafoND