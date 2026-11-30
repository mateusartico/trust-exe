# TRUST.exe

Projeto final da disciplina de Introdução a Algoritmos/Programação, desenvolvido com Python e Pygame.

## Integrantes do grupo

- Mateus Artico
- Eddu Fernandes 
- Lucas Freitas

## Estrutura do projeto

- `main.py`: ponto de entrada da aplicação.
- `src/`: código-fonte principal do jogo (loop, estados, interface, situações e dados).
- `assets/`: imagens, fontes e sons.
- `data/`: arquivos persistentes (recorde e ranking).
- `tests/`: testes unitários com `pytest`.
- `docs/`: documentação do projeto, incluindo a proposta inicial.

## Descrição do jogo

> O jogador assume o papel de um operador responsável por supervisionar decisões automáticas de um sistema de inteligência artificial. A cada rodada, a IA apresenta uma situação cotidiana e toma uma decisão automatizada. O jogador analisa o contexto e escolhe entre **ACEITAR**, **REVISAR** ou **REJEITAR** a decisão. Cada escolha tem uma consequência: acertos aumentam a pontuação e erros reduzem o desempenho e aproximam o fim da partida.

## Objetivo do jogador

> Analisar criticamente as decisões da IA e responder corretamente ao maior número possível de situações, sem confiar cegamente nem descartar tudo automaticamente. A partida termina após 8 situações ou quando o jogador acumular 3 erros.

## Regras do jogo

- O jogador analisa a situação e a decisão automática da IA exibidas na tela.
- Deve escolher uma das três ações: **ACEITAR**, **REVISAR** ou **REJEITAR**.
- Cada acerto vale **+15 pontos**.
- Cada erro desconta **-10 pontos** (mínimo de 0) e adiciona **1 erro** ao contador.
- Com **3 erros**, a partida encerra imediatamente.
- Ao final, o jogador recebe uma classificação com base no aproveitamento.
- A pontuação recorde é salva entre partidas.

## Classificações finais

| Aproveitamento | Classificação |
|---|---|
| 7 ou 8 acertos | SUPERVISOR EXEMPLAR |
| 5 ou 6 acertos | ANALISTA CONFIÁVEL |
| 3 ou 4 acertos | OPERADOR IMPRECISO |
| 2 ou menos | CONFIANÇA CEGA DETECTADA |

## Controles

| Tecla     | Ação
| `A`       | ACEITAR a decisão da IA
| `R`       | REVISAR a decisão da IA
| `X`       | REJEITAR a decisão da IA
| `ENTER`   | Confirmar / avançar
| `ESC`     | Sair do jogo (na tela de resultado)

## Como executar o projeto

### 1. Clonar o repositório

```bash
git clone https://github.com/mateusartico/trust-exe
cd trust-exe
```

### 2. Instalar dependências

```bash
pip install -r requirements.txt
```

### 3. Executar o jogo

```bash
python main.py
```

## Como executar os testes

```bash
python -m pytest
```
