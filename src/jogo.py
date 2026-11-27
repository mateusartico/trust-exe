import pygame
import random

from src.config import (
    LARGURA_TELA, ALTURA_TELA, FPS,
    TITULO_JOGO, TOTAL_SITUACOES,
    CAMINHO_RECORDE, CAMINHO_RANKING,
)
from src.situacoes import SITUACOES
from src.funcoes import (
    avaliar_resposta,
    calcular_pontos,
    atualizar_erros,
    jogo_acabou,
    calcular_resultado,
    jogador_perdeu,
)
from src.dados import (
    carregar_recorde,
    salvar_recorde,
    salvar_no_ranking,
)
from src.interface import (
    desenhar_tela_inicial,
    desenhar_situacao,
    desenhar_feedback,
    desenhar_tela_resultado,
)

# Estados possíveis da máquina de estados do jogo
ESTADO_INICIO     = "inicio"
ESTADO_JOGANDO    = "jogando"
ESTADO_FEEDBACK   = "feedback"
ESTADO_RESULTADO  = "resultado"


def _sortear_situacoes():
    """Retorna uma lista embaralhada com TOTAL_SITUACOES situações."""
    copia = SITUACOES[:]
    random.shuffle(copia)
    return copia[:TOTAL_SITUACOES]

# versao anterior usava lista fixa, agora embaralha a cada partida


def executar_jogo():
    """Loop principal do TRUST.exe com máquina de estados."""
    pygame.init()
    tela = pygame.display.set_mode((LARGURA_TELA, ALTURA_TELA))
    pygame.display.set_caption(TITULO_JOGO)
    relogio = pygame.time.Clock()

    recorde = carregar_recorde(CAMINHO_RECORDE)

    # Variáveis de partida
    situacoes     = []
    indice        = 0
    pontos        = 0
    erros         = 0
    feedback_txt  = ""
    acertou_last  = False
    resultado     = ""

    estado = ESTADO_INICIO
    rodando = True

    while rodando:
        relogio.tick(FPS)

        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                rodando = False

            if evento.type == pygame.KEYDOWN:

                # --- Tela inicial ---
                if estado == ESTADO_INICIO:
                    if evento.key == pygame.K_RETURN:
                        situacoes = _sortear_situacoes()
                        indice    = 0
                        pontos    = 0
                        erros     = 0
                        estado    = ESTADO_JOGANDO

                # --- Tela de jogo ---
                elif estado == ESTADO_JOGANDO:
                    acao = None
                    if evento.key == pygame.K_a:
                        acao = "ACEITAR"
                    elif evento.key == pygame.K_r:
                        acao = "REVISAR"
                    elif evento.key == pygame.K_x:
                        acao = "REJEITAR"

                    if acao is not None:
                        situacao_atual = situacoes[indice]
                        acertou_last   = avaliar_resposta(acao, situacao_atual["resposta_certa"])
                        feedback_txt   = situacao_atual["feedback"][acao]
                        pontos         = calcular_pontos(pontos, acertou_last)
                        erros          = atualizar_erros(erros, acertou_last)
                        estado         = ESTADO_FEEDBACK

                # --- Tela de feedback ---
                elif estado == ESTADO_FEEDBACK:
                    if evento.key == pygame.K_RETURN:
                        indice += 1
                        if jogo_acabou(erros, indice, len(situacoes)):
                            resultado = calcular_resultado(pontos, erros, len(situacoes))
                            if pontos > recorde:
                                recorde = pontos
                                salvar_recorde(CAMINHO_RECORDE, recorde)
                            salvar_no_ranking(CAMINHO_RANKING, pontos, resultado)
                            estado = ESTADO_RESULTADO
                        else:
                            estado = ESTADO_JOGANDO

                # --- Tela de resultado ---
                elif estado == ESTADO_RESULTADO:
                    if evento.key == pygame.K_RETURN:
                        situacoes = _sortear_situacoes()
                        indice    = 0
                        pontos    = 0
                        erros     = 0
                        estado    = ESTADO_JOGANDO
                    elif evento.key == pygame.K_ESCAPE:
                        rodando = False

        # --- Renderização por estado ---
        if estado == ESTADO_INICIO:
            desenhar_tela_inicial(tela)

        elif estado == ESTADO_JOGANDO:
            desenhar_situacao(
                tela,
                situacoes[indice],
                indice + 1,
                len(situacoes),
                pontos,
                erros,
            )

        elif estado == ESTADO_FEEDBACK:
            desenhar_situacao(
                tela,
                situacoes[indice],
                indice + 1,
                len(situacoes),
                pontos,
                erros,
            )
            desenhar_feedback(tela, feedback_txt, acertou_last)

        elif estado == ESTADO_RESULTADO:
            desenhar_tela_resultado(tela, pontos, erros, len(situacoes), resultado, recorde)

        pygame.display.flip()

    pygame.quit()
