import random  # Biblioteca usada para embaralhar cartas e sortear poderes
import time    # Biblioteca usada para dar pausas dramáticas (em segundos) no terminal

# ==============================================================================
# 1. FUNÇÃO PARA CRIAR E EMBARALHAR O BARALHO
# ==============================================================================
def criar_baralho():
    # Dicionário que liga o nome da carta (chave) ao seu valor numérico (valor)
    valores = {
        "A": 1, "2": 2, "3": 3, "4": 4, "5": 5, "6": 6,
        "7": 7, "8": 8, "9": 9, "10": 10, "J": 10, "Q": 10, "K": 10
    }
    baralho = []  # Lista vazia que vai receber as 52 cartas
    
    # Dois laços 'for' aninhados: combinam cada naipe com todas as 13 cartas
    for naipe in ["♠", "♥", "♦", "♣"]:
        for nome, val in valores.items():
            # Cada carta é um dicionário com 3 informações
            carta = {"nome": nome, "naipe": naipe, "valor": val}
            baralho.append(carta)  # Adiciona a carta na lista do baralho
            
    random.shuffle(baralho)  # Embaralha a lista de 52 cartas aleatoriamente
    return baralho           # Devolve o baralho pronto para quem chamou a função

# ==============================================================================
# 2. FUNÇÃO PARA SOMAR OS PONTOS DE UMA MÃO
# ==============================================================================
def calcular_pontos(mao):
    # Percorre todas as cartas da lista 'mao' e soma a chave "valor" de cada uma
    total = 0
    for carta in mao:
        total += carta["valor"]
    return total

# ==============================================================================
# 3. FUNÇÃO PARA DESENHAR AS CARTAS LADO A LADO NO TERMINAL
# ==============================================================================
def mostrar_mao(dono, mao):
    print(f"\n>>> {dono.upper()} | PONTOS: [ {calcular_pontos(mao)} / 21 ] <<<")
    
    # Monta as 4 linhas horizontais das cartas para que apareçam uma do lado da outra
    l1 = "".join("┌─────┐ " for _ in mao)
    l2 = "".join(f"│ {c['nome']:<2}  │ " for c in mao)
    l3 = "".join(f"│  {c['naipe']}  │ " for c in mao)
    l4 = "".join("└─────┘ " for _ in mao)
    print(f"{l1}\n{l2}\n{l3}\n{l4}")

# ==============================================================================
# 4. FUNÇÃO PARA SORTEAR UM PODER ALEATÓRIO A CADA RODADA
# ==============================================================================
def sortear_poder():
    # Lista de dicionários contendo os 4 tipos de poderes possíveis
    poderes = [
        {"id": "espiar", "nome": "Visão Mística (Espia o topo do baralho)"},
        {"id": "reciclar", "nome": "Reciclagem (Descarta a última carta)"},
        {"id": "sabotar", "nome": "Sabotagem (Joga carta na mão do rival)"},
        {"id": "sorte", "nome": "Sorte Pequena (Puxa carta de 1 a 4)"}
    ]
    return random.choice(poderes)  # Escolhe e devolve 1 poder aleatório da lista

# ==============================================================================
# 5. FUNÇÃO QUE EXECUTA O EFEITO DO PODER (Serve para Você e para o Computador)
# ==============================================================================
def executar_poder(poder, quem_usa, mao_propria, mao_rival, baralho):
    print(f"\n⚡ {quem_usa} ativou: [{poder['nome']}]!")
    
    # PODER 1: Olha a última carta do baralho (índice -1) sem removê-la
    if poder["id"] == "espiar":
        topo = baralho[-1]
        if quem_usa == "VOCÊ":
            print(f"🔮 Topo do baralho: [{topo['nome']}{topo['naipe']}] (vale {topo['valor']})")
        # Se o computador usar e perceber que vai estourar 21, ele descarta a carta do topo
        elif calcular_pontos(mao_propria) + topo["valor"] > 21:
            baralho.pop()
            print("💻 COMPUTADOR: 'Carta ruim no topo... Descartei ela!'")

    # PODER 2: Remove a última carta da própria mão usando .pop()
    elif poder["id"] == "reciclar" and len(mao_propria) > 0:
        lixo = mao_propria.pop()
        print(f"🗑️ Carta descartada: [{lixo['nome']}{lixo['naipe']}]")

    # PODER 3: Tira uma carta do baralho e adiciona (.append) na mão do adversário
    elif poder["id"] == "sabotar":
        carta = baralho.pop()
        mao_rival.append(carta)
        print(f"💣 Uma carta [{carta['nome']}{carta['naipe']}] foi jogada na mão do adversário!")

    # PODER 4: Procura no baralho a primeira carta com valor <= 4 e puxa ela
    elif poder["id"] == "sorte":
        for i in range(len(baralho)):
            if baralho[i]["valor"] <= 4:
                boa = baralho.pop(i)  # Remove da posição específica 'i'
                mao_propria.append(boa)
                print(f"🍀 Carta baixa puxada: [{boa['nome']}{boa['naipe']}]")
                break
    time.sleep(1)

# ==============================================================================
# 6. FUNÇÃO DE SALVAMENTO DE EMERGÊNCIA (Quando passa de 21)
# ==============================================================================
def salvamento_emergencia(quem, mao, mochila):
    # Se não passou de 21, retorna False (não estourou)
    if calcular_pontos(mao) <= 21:
        return False
        
    # Procura na mochila se o jogador/computador tem o poder "reciclar" guardado
    for i in range(len(mochila)):
        if mochila[i]["id"] == "reciclar":
            if quem == "VOCÊ":
                resp = input("\n⚠️ PASSOU DE 21! Usar [Reciclagem] da mochila para se salvar? [S/N]: ").upper()
                if resp != "S":
                    return True  # Não quis usar, então confirma que estourou (True)
            poder = mochila.pop(i)  # Gasta o poder da mochila
            executar_poder(poder, quem, mao, [], [])
            return calcular_pontos(mao) > 21  # Verifica se ainda está acima de 21
    return True  # Estourou e não tinha poder para salvar

# ==============================================================================
# 7. FUNÇÃO QUE CONTROLA UMA JOGADA DO COMPUTADOR (Inteligência Artificial)
# ==============================================================================
def jogada_computador(mao_comp, mao_jog, baralho, mochila_comp):
    print("\n--- Vez do Computador ---")
    time.sleep(1)
    pts_comp = calcular_pontos(mao_comp)

    # Percorre os poderes acumulados do computador para decidir se usa algum
    for i in range(len(mochila_comp)):
        p = mochila_comp[i]
        # Usa sabotagem se já tiver 13 ou mais pontos
        if p["id"] == "sabotar" and pts_comp >= 13:
            executar_poder(mochila_comp.pop(i), "COMPUTADOR", mao_comp, mao_jog, baralho)
            return False  # False indica que o computador NÃO parou ainda
        # Usa sorte pequena se estiver perto de 21 (entre 17 e 20)
        if p["id"] == "sorte" and 17 <= pts_comp <= 20:
            executar_poder(mochila_comp.pop(i), "COMPUTADOR", mao_comp, mao_jog, baralho)
            return False
        # Usa espiar antes de comprar carta
        if p["id"] == "espiar" and pts_comp >= 12:
            executar_poder(mochila_comp.pop(i), "COMPUTADOR", mao_comp, mao_jog, baralho)
            break

    # Regra de parada: se tiver 18 ou mais pontos, o computador decide parar
    if pts_comp >= 18:
        print("COMPUTADOR: 'Estou satisfeito com meus pontos. Eu paro!'")
        return True  # True indica que o computador PAROU

    # Caso contrário, compra uma carta oculta
    print("COMPUTADOR: 'Vou comprar uma carta oculta.'")
    mao_comp.append(baralho.pop())
    time.sleep(1)
    return False

# ==============================================================================
# 8. FUNÇÃO PRINCIPAL DE UMA RODADA (Turnos alternados)
# ==============================================================================
def jogar_rodada(rodada, placar, mochila_j, mochila_c):
    baralho = criar_baralho()
    # Cada um começa a rodada com 1 carta tirada do baralho
    mao_j, mao_c = [baralho.pop()], [baralho.pop()]
    
    # Os dois ganham +1 poder aleatório acumulado na mochila a cada rodada
    mochila_j.append(sortear_poder())
    mochila_c.append(sortear_poder())
    
    # Variáveis booleanas de controle para saber quem já parou
    parou_j, parou_c = False, False

    print(f"\n{'='*55}\n RODADA {rodada} | PLACAR: Você {placar['J']} x {placar['C']} Computador\n{'='*55}")

    # O loop continua enquanto PELO MENOS UM dos dois não tiver parado
    while not (parou_j and parou_c):
        
        # --- TURNO DO JOGADOR ---
        if not parou_j:
            print(f"\n{'-'*55}\n💻 COMPUTADOR -> PONTOS: [ {calcular_pontos(mao_c)} / 21 ] | Cartas ocultas: {len(mao_c)}")
            mostrar_mao("Você", mao_j)
            
            # Lista os poderes disponíveis na mochila do jogador
            print("🎒 SEUS PODERES ACUMULADOS:")
            for idx, p in enumerate(mochila_j):
                print(f"   [{idx + 3}] {p['nome']}")
            print("-" * 55)

            if calcular_pontos(mao_j) == 21:
                print("🎯 21 CRAVADO! Você parou.")
                parou_j = True
            else:
                op = input("[1] Comprar | [2] Parar | [3+] Usar Poder: ")
                
                if op == "1":
                    nova = baralho.pop()
                    mao_j.append(nova)
                    print(f"\n🃏 Comprou: [{nova['nome']}{nova['naipe']}]")
                    mostrar_mao("Você", mao_j)
                    # Checa se estourou e se não conseguiu se salvar com poder
                    if salvamento_emergencia("VOCÊ", mao_j, mochila_j):
                        break
                        
                elif op == "2":
                    parou_j = True
                    
                # Verifica se o usuário digitou um número correspondente a um poder da mochila
                elif op.isdigit() and 3 <= int(op) < 3 + len(mochila_j):
                    poder_escolhido = mochila_j.pop(int(op) - 3)
                    executar_poder(poder_escolhido, "VOCÊ", mao_j, mao_c, baralho)
                    if salvamento_emergencia("VOCÊ", mao_j, mochila_j):
                        break
                    continue  # Volta para o menu do jogador para ele decidir se compra ou para

        # --- TURNO DO COMPUTADOR ---
        if not parou_c:
            parou_c = jogada_computador(mao_c, mao_j, baralho, mochila_c)
            # Checa se alguém estourou após a jogada do computador
            if salvamento_emergencia("COMPUTADOR", mao_c, mochila_c) or salvamento_emergencia("VOCÊ", mao_j, mochila_j):
                break

    # --- REVELAÇÃO FINAL E CONTAGEM DE PONTOS DA RODADA ---
    print(f"\n{'='*55}\n REVELAÇÃO FINAL DA RODADA\n{'='*55}")
    mostrar_mao("Você", mao_j)
    mostrar_mao("Computador", mao_c)
    pj, pc = calcular_pontos(mao_j), calcular_pontos(mao_c)

    if pj > 21 or (pc <= 21 and pc > pj):
        print("\n❌ DERROTA! Ponto para o Computador.")
        placar["C"] += 1
    elif pc > 21 or pj > pc:
        print("\n🏆 VITÓRIA! Ponto para Você.")
        placar["J"] += 1
    else:
        print("\n🤝 EMPATE!")

# ==============================================================================
# 9. BLOCO DE EXECUÇÃO PRINCIPAL (Inicia o jogo e controla o loop de rodadas)
# ==============================================================================
placar = {"J": 0, "C": 0}
mochila_jogador, mochila_computador = [], []
rodada = 1

while True:
    jogar_rodada(rodada, placar, mochila_jogador, mochila_computador)
    rodada += 1
    if input("\nPróxima rodada? [S/N]: ").strip().upper() != "S":
        print(f"\nPLACAR FINAL: Você {placar['J']} x {placar['C']} Computador")
        break