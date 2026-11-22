import pygame
from src.config import (
    LARGURA_TELA, ALTURA_TELA,
    PRETO, VERDE, VERDE_ESCURO, CINZA, BRANCO, VERMELHO, AMARELO,
)

# Margens e espaçamentos
MARGEM        = 40
LINHA_ALTURA  = 28


def _fonte(tamanho, negrito=False):
    """Retorna uma fonte monoespaçada do sistema."""
    return pygame.font.SysFont("monospace", tamanho, bold=negrito)


def _renderizar_texto_quebrado(surface, texto, fonte, cor, x, y, largura_max):
    """Desenha um texto com quebras de linha manuais (\n) e automáticas."""
    linhas_brutas = texto.split("\n")
    y_atual = y
    for linha in linhas_brutas:
        palavras = linha.split(" ")
        linha_atual = ""
        for palavra in palavras:
            teste = linha_atual + palavra + " "
            if fonte.size(teste)[0] > largura_max and linha_atual:
                surface.blit(fonte.render(linha_atual.rstrip(), True, cor), (x, y_atual))
                y_atual += LINHA_ALTURA
                linha_atual = palavra + " "
            else:
                linha_atual = teste
        if linha_atual.strip():
            surface.blit(fonte.render(linha_atual.rstrip(), True, cor), (x, y_atual))
            y_atual += LINHA_ALTURA
    return y_atual


def desenhar_tela_inicial(surface):
    """Desenha a tela de boas-vindas."""
    surface.fill(PRETO)
    fonte_titulo = _fonte(38, negrito=True)
    fonte_sub    = _fonte(16)
    fonte_dica   = _fonte(14)

    titulo = fonte_titulo.render("TRUST.exe", True, VERDE)
    surface.blit(titulo, (LARGURA_TELA // 2 - titulo.get_width() // 2, 160))

    subtitulo = fonte_sub.render("Sistema de Supervisão de Inteligência Artificial", True, CINZA)
    surface.blit(subtitulo, (LARGURA_TELA // 2 - subtitulo.get_width() // 2, 215))

    instrucoes = [
        "A cada rodada, uma IA tomará uma decisão.",
        "Você deve: ACEITAR, REVISAR ou REJEITAR.",
        "",
        f"Você tem até 3 erros antes do encerramento.",
        "Decisões corretas valem +15 pts.",
        "Decisões erradas custam -10 pts.",
    ]
    y = 290
    for linha in instrucoes:
        txt = fonte_dica.render(linha, True, CINZA)
        surface.blit(txt, (LARGURA_TELA // 2 - txt.get_width() // 2, y))
        y += 24

    iniciar = fonte_sub.render("[ ENTER ] para iniciar", True, VERDE)
    surface.blit(iniciar, (LARGURA_TELA // 2 - iniciar.get_width() // 2, 500))


def desenhar_situacao(surface, situacao, indice, total, pontos, erros):
    """Desenha a tela de uma situação com a decisão da IA e as opções."""
    surface.fill(PRETO)
    fonte_p  = _fonte(13)
    fonte_m  = _fonte(15)
    fonte_g  = _fonte(16, negrito=True)
    fonte_hd = _fonte(12)

    # Cabeçalho
    cabecalho = f"TRUST.exe  |  Situação {indice}/{total}  |  Pts: {pontos}  |  Erros: {erros}/3"
    hd = fonte_hd.render(cabecalho, True, VERDE_ESCURO)
    surface.blit(hd, (MARGEM, 14))
    pygame.draw.line(surface, VERDE_ESCURO, (MARGEM, 32), (LARGURA_TELA - MARGEM, 32), 1)

    # Situação
    rotulo_sit = fonte_p.render(">> SITUAÇÃO DETECTADA:", True, CINZA)
    surface.blit(rotulo_sit, (MARGEM, 52))
    y_apos = _renderizar_texto_quebrado(
        surface, situacao["descricao"], fonte_m, BRANCO,
        MARGEM, 76, LARGURA_TELA - MARGEM * 2
    )

    # Decisão da IA
    y_ia = y_apos + 20
    rotulo_ia = fonte_p.render(">> DECISÃO AUTOMÁTICA DA IA:", True, CINZA)
    surface.blit(rotulo_ia, (MARGEM, y_ia))
    decisao = fonte_g.render(situacao["decisao_ia"], True, AMARELO)
    surface.blit(decisao, (MARGEM, y_ia + 22))

    # Separador
    pygame.draw.line(surface, VERDE_ESCURO,
                     (MARGEM, y_ia + 52), (LARGURA_TELA - MARGEM, y_ia + 52), 1)

    # Opções
    y_op = y_ia + 68
    rotulo_op = fonte_p.render(">> SUA DECISÃO:", True, CINZA)
    surface.blit(rotulo_op, (MARGEM, y_op))

    opcoes = [
        ("[A] ACEITAR",  VERDE),
        ("[R] REVISAR",  AMARELO),
        ("[X] REJEITAR", VERMELHO),
    ]
    x_op = MARGEM
    for texto, cor in opcoes:
        btn = fonte_g.render(texto, True, cor)
        surface.blit(btn, (x_op, y_op + 26))
        x_op += btn.get_width() + 48


def desenhar_feedback(surface, feedback_texto, acertou):
    """Sobrepõe um painel de feedback sobre a tela atual."""
    overlay = pygame.Surface((LARGURA_TELA, ALTURA_TELA), pygame.SRCALPHA)
    overlay.fill((0, 0, 0, 185))
    surface.blit(overlay, (0, 0))

    fonte_m  = _fonte(15)
    fonte_p  = _fonte(14)
    cor_tit  = VERDE if acertou else VERMELHO
    titulo   = "[ CORRETO ]" if acertou else "[ INCORRETO ]"

    tit = fonte_m.render(titulo, True, cor_tit)
    surface.blit(tit, (LARGURA_TELA // 2 - tit.get_width() // 2, 220))

    _renderizar_texto_quebrado(
        surface, feedback_texto, fonte_p, BRANCO,
        MARGEM + 60, 258, LARGURA_TELA - (MARGEM + 60) * 2
    )

    dica = fonte_p.render("[ ENTER ] continuar", True, CINZA)
    surface.blit(dica, (LARGURA_TELA // 2 - dica.get_width() // 2, 360))


def desenhar_tela_resultado(surface, pontos, erros, total_situacoes, resultado, recorde):
    """Desenha a tela final com resumo da partida."""
    surface.fill(PRETO)
    fonte_tit = _fonte(28, negrito=True)
    fonte_m   = _fonte(16)
    fonte_p   = _fonte(14)
    fonte_hd  = _fonte(13)

    acertos = total_situacoes - erros

    # Título
    cor_res = VERDE if "EXEMPLAR" in resultado or "CONFIÁVEL" in resultado else VERMELHO
    tit = fonte_tit.render(resultado, True, cor_res)
    surface.blit(tit, (LARGURA_TELA // 2 - tit.get_width() // 2, 130))

    pygame.draw.line(surface, VERDE_ESCURO,
                     (MARGEM, 175), (LARGURA_TELA - MARGEM, 175), 1)

    # Estatísticas
    stats = [
        f"Pontuação final : {pontos} pts",
        f"Acertos         : {acertos}/{total_situacoes}",
        f"Erros           : {erros}/3",
        f"Recorde         : {recorde} pts",
    ]
    y = 200
    for linha in stats:
        txt = fonte_m.render(linha, True, BRANCO)
        surface.blit(txt, (LARGURA_TELA // 2 - txt.get_width() // 2, y))
        y += 36

    pygame.draw.line(surface, VERDE_ESCURO,
                     (MARGEM, y + 10), (LARGURA_TELA - MARGEM, y + 10), 1)

    # Rodapé
    dica = fonte_p.render("[ ENTER ] jogar novamente    [ ESC ] sair", True, CINZA)
    surface.blit(dica, (LARGURA_TELA // 2 - dica.get_width() // 2, y + 30))
