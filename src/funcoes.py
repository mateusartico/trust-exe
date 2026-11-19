from src.config import PONTOS_ACERTO, PONTOS_ERRO, MAX_ERROS


def avaliar_resposta(acao_jogador, resposta_certa):
    """Retorna True se a ação do jogador bate com a resposta correta."""
    return acao_jogador == resposta_certa


def calcular_pontos(pontos_atual, acertou):
    """Soma ou subtrai pontos com base no acerto."""
    if acertou:
        return pontos_atual + PONTOS_ACERTO
    return max(0, pontos_atual + PONTOS_ERRO)


def atualizar_erros(erros_atual, acertou):
    """Incrementa o contador de erros se a resposta estiver errada."""
    if not acertou:
        return erros_atual + 1
    return erros_atual


def jogo_acabou(erros, indice_situacao, total_situacoes):
    """Retorna True se o jogador esgotou os erros ou terminou todas as situações."""
    return erros >= MAX_ERROS or indice_situacao >= total_situacoes


def calcular_resultado(pontos, erros, total_situacoes):
    """Retorna uma string com a classificação final do jogador."""
    acertos = total_situacoes - erros
    percentual = acertos / total_situacoes

    if percentual >= 0.875:
        return "SUPERVISOR EXEMPLAR"
    elif percentual >= 0.625:
        return "ANALISTA CONFIÁVEL"
    elif percentual >= 0.375:
        return "OPERADOR IMPRECISO"
    else:
        return "CONFIANÇA CEGA DETECTADA"


def limitar_valor(valor, minimo, maximo):
    """Mantém um valor dentro do intervalo [minimo, maximo]."""
    if valor < minimo:
        return minimo
    if valor > maximo:
        return maximo
    return valor


def jogador_perdeu(erros):
    """Indica se o jogador atingiu o limite de erros."""
    return erros >= MAX_ERROS
