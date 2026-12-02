# Jogo de 21 (Blackjack) - Edição Poderes vs. Computador Malvado

## 1. Descrição do Projeto
* **Autor:** [João Pedro Rodrigues Moreira]
* **Disciplina:** Computação para Engenharia (CPE) - 2º Semestre 2026
* **Proposta:** O projeto resolve o entretenimento interativo via terminal recriando o clássico jogo de cartas 21 (Blackjack) em turnos alternados contra um oponente automatizado ("Computador").
* **Funcionamento:**
  * **Entrada:** O programa recebe comandos numéricos do jogador via teclado (`1` para comprar carta, `2` para parar, `3+` para ativar poderes acumulados) e respostas `[S/N]` para salvamento de emergência ou novas rodadas.
  * **Processamento:** Utiliza listas de dicionários para gerar e embaralhar um baralho de 52 cartas, calcula pontuações (Ás = 1; J, Q, K = 10), gerencia mochilas de poderes aleatórios e executa a tomada de decisão do oponente.
  * **Saída:** Exibe no terminal o placar geral das rodadas, a pontuação atual do oponente (com cartas ocultas), a visualização gráfica em caracteres das cartas do jogador e o resultado final de cada partida.

## 2. Requisitos de Instalação
* **Python:** Versão 3.14.7
* **Git:** Necessário para clonar o repositório.
* **Bibliotecas:** Este projeto utiliza **apenas a biblioteca padrão do Python** (`random` e `time`), não exigindo instalação de pacotes externos.
* **Sistemas Operacionais testados:** Windows 11 
* **Arquivos principais:**
  * `jogo21.py`: Arquivo principal contendo toda a lógica e execução do jogo.
  * `requirements.txt`: Arquivo mantido vazio (sem dependências externas).
  * `.gitignore`: Ignora pastas temporárias (`.venv` e `__pycache__`).

## 3. Clonagem do Repositório
```bash
git clone [https://github.com/Adrian-JrP/jogo-21-cpe.git](https://github.com/Adrian-JrP/jogo-21-cpe.git)
cd jogo-21-cpe