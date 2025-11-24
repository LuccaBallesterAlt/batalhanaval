import random
import json
import os

SCORE_FILE = "scores.json"

#funções de criar tabuleiro

def criar_tabuleiro(tamanho):
    return [["~" for _ in range(tamanho)] for _ in range(tamanho)]

def imprimir_tabuleiro(tabuleiro):
    print("  0  1  2  3  4") 
    for i, linha in enumerate(tabuleiro):
        padded_linha = [celula.ljust(2) for celula in linha]
        print(f"{i} {''.join(padded_linha)}")
    print()

def posicionar_navios(tabuleiro, qtd_navios):
    tamanho = len(tabuleiro)
    navios_colocados = 0
    while navios_colocados < qtd_navios:
        linha = random.randint(0, tamanho - 1)
        coluna = random.randint(0, tamanho - 1)
        
        if tabuleiro[linha][coluna] != "🚢":
            tabuleiro[linha][coluna] = "🚢"
            navios_colocados += 1
            
    # funçoes de score

def carregar_scores():
    
    try:
        with open(SCORE_FILE, 'r') as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}

def salvar_score(nome, pontos):
    scores = carregar_scores()
    
    registro_atual = scores.get(nome)
    
    eh_formato_antigo = registro_atual is not None and not isinstance(registro_atual, int)
    
    if registro_atual is None or eh_formato_antigo or pontos > registro_atual:
        scores[nome] = pontos
        with open(SCORE_FILE, 'w') as f:
            json.dump(scores, f, indent=4)
        return True
    return False

def mostrar_scores():
    scores = carregar_scores()
    print("\n-=-=-=-=-= Placar =-=-=-=-=-")
    if not scores:
        print("Nenhum placar registrado.")
        return
        
    scores_validos = {k: v for k, v in scores.items() if isinstance(v, int)}
    
    if not scores_validos:
        print("Nenhum placar válido encontrado")
        return
        
    sorted_scores = sorted(scores_validos.items(), key=lambda item: item[1], reverse=True)
    
    for nome, pontos in sorted_scores:
        print(f"Jogador: {nome} | Recorde: {pontos} pontos")

def calcular_pontuacao(navios_afundados, tentativas_restantes):
    return (navios_afundados * 100) + (tentativas_restantes * 50)

####

### funçoes de debug

def simular_vitoria_debug(nome):
    qtd_navios = 3
    tentativas_sobrando = random.randint(1, 5)
    pontos = calcular_pontuacao(qtd_navios, tentativas_sobrando)
    
    print(f"Simulação de Vitória para {nome}")
    print("Ganhou!!")
    print(f"Pontuação simulada: {pontos}!!")
    
    if salvar_score(nome, pontos):
        print("Novo Recorde registrado!!")

def simular_derrota_debug(nome):
    navios_afundados = random.randint(0, 2)
    # Variável definida:
    tentativas_sobrando = 0 
    pontos = calcular_pontuacao(navios_afundados, tentativas_sobrando) 
    
    print(f"Simulação de Derrota para {nome}")
    print("Perdeu!!")
    print(f"Pontuação simulada: {pontos}!!")
    
    if salvar_score(nome, pontos):
        print("Novo Recorde registrado (mesmo perdendo)!!")
        
        ###
        
        ##games

def jogar_batalha_naval(nome_jogador):
    tamanho = 5
    qtd_navios = 3
    
    tabuleiro_visivel = criar_tabuleiro(tamanho)
    tabuleiro_oculto = criar_tabuleiro(tamanho)
    
    posicionar_navios(tabuleiro_oculto, qtd_navios)
    
    tentativas = 10
    navios_afundados = 0
    
    print(f"\n-=-=-=-=-= Partida: {nome_jogador} -=-=-=-=-=-")
    
    while tentativas > 0 and navios_afundados < qtd_navios:
        imprimir_tabuleiro(tabuleiro_visivel)
        
        try:
            linha_input = input("Linha (0-4): ")
            coluna_input = input("Coluna (0-4): ")
            
            if not linha_input or not coluna_input:
                print("Digite um número.")
                continue
                
            linha = int(linha_input)
            coluna = int(coluna_input)
        except ValueError:
            print("Apenas números inteiros ne...")
            continue

        if linha < 0 or linha >= tamanho or coluna < 0 or coluna >= tamanho:
            print("Posição inválida")
            continue
            
        if tabuleiro_visivel[linha][coluna] != "~":
            print("Você já jogou nessa posição, tenta outra.")
            continue

        if tabuleiro_oculto[linha][coluna] == "🚢":
            print("Acertou um navio.")
            tabuleiro_visivel[linha][coluna] = "X"
            navios_afundados += 1
        else:
            print("Água. Você errou.")
            tabuleiro_visivel[linha][coluna] = "o"
            tentativas -= 1
            
        print(f"Tentativas restantes: {tentativas}")

    print("-=-=-=-=-= Fim de Jogo -=-=-=-=-=-")
    imprimir_tabuleiro(tabuleiro_visivel)
    
    pontos = calcular_pontuacao(navios_afundados, tentativas)
    
    if navios_afundados == qtd_navios:
        print("Ganhou!!")
    else:
        print("Perdeu!!")
        print("Localização dos navios restantes:")
        imprimir_tabuleiro(tabuleiro_oculto)

    print(f"Tua pontuação final: {pontos}!!")
    
    if salvar_score(nome_jogador, pontos):
        print("Boa! Novo Recorde Pessoal!!")

def debug_menu():
    while True:

        print("\n-=-=-=-=-= Debug -=-=-=-=-=-")
        print("1 - Ver Tabuleiro Gerado (Spoiler)")
        print("2 - Simular Vitória (Pós-game)")
        print("3 - Simular Derrota (Pós-game)")
        print("0 - Voltar")
        
        try:
            opcao_input = input("Escolha uma opção: ")
            if not opcao_input: continue
            opcao_debug = int(opcao_input)
        except ValueError:
            continue
            
        if opcao_debug == 1:
            tab_oculto_temp = criar_tabuleiro(5)
            posicionar_navios(tab_oculto_temp, 3)
            print("Tabuleiro Oculto de Teste:")
            imprimir_tabuleiro(tab_oculto_temp)
            
        elif opcao_debug == 2:
            nome = input("Nome para o score simulado: ")
            if nome:
                simular_vitoria_debug(nome)
            
        elif opcao_debug == 3:
            nome = input("Nome para o score simulado: ")
            if nome:
                simular_derrota_debug(nome)
            
        elif opcao_debug == 0:
            return

def main():
    while True:
        print("\n-=-=-=-=-= Menu Principal -=-=-=-=-=-")
        print("1 - Jogar")
        print("2 - Debug")
        print("3 - Ver Placar")
        print("0 - Sair")
        
        try:
            opcao_input = input("Opção: ")
            if not opcao_input: continue
            opcao = int(opcao_input)
        except ValueError:
            print("Opção inválida.")
            continue
        
        if opcao == 1:
            nome = input("Digite seu nome: ")
            if not nome:
                print("Nome inválido.")
                continue
            jogar_batalha_naval(nome)
            
        elif opcao == 2:
            debug_menu()

        elif opcao == 3:
            mostrar_scores()
            
        elif opcao == 0:
            print("Saindo do jogo...")
            break
        else:
            print("Opção inválida.")

if __name__ == "__main__":
    main()