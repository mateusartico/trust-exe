from src.funcoes import (
    avaliar_resposta,
    calcular_pontos,
    atualizar_erros,
    jogo_acabou,
    calcular_resultado,
    limitar_valor,
    jogador_perdeu,
)


def test_avaliar_resposta_correta():
    """Deve retornar True quando a ação do jogador é a resposta certa."""
    assert avaliar_resposta("REVISAR", "REVISAR") is True


def test_avaliar_resposta_errada():
    """Deve retornar False quando a ação do jogador está errada."""
    assert avaliar_resposta("ACEITAR", "REJEITAR") is False


def test_calcular_pontos_acerto():
    """Deve somar 15 pontos ao acertar."""
    assert calcular_pontos(20, True) == 35


def test_calcular_pontos_erro():
    """Deve subtrair 10 pontos ao errar."""
    assert calcular_pontos(20, False) == 10


def test_calcular_pontos_nao_fica_negativo():
    """Pontuação não deve ficar abaixo de zero."""
    assert calcular_pontos(5, False) == 0


def test_atualizar_erros_incrementa():
    """Deve incrementar erros quando a resposta estiver errada."""
    assert atualizar_erros(1, False) == 2


def test_atualizar_erros_nao_muda_no_acerto():
    """Não deve alterar erros quando a resposta estiver correta."""
    assert atualizar_erros(1, True) == 1


def test_jogo_acabou_por_erros():
    """Deve encerrar quando o jogador atingir 3 erros."""
    assert jogo_acabou(3, 2, 8) is True


def test_jogo_acabou_por_situacoes():
    """Deve encerrar quando todas as situações forem respondidas."""
    assert jogo_acabou(0, 8, 8) is True


def test_jogo_nao_acabou():
    """Não deve encerrar quando ainda há situações e erros disponíveis."""
    assert jogo_acabou(1, 4, 8) is False


def test_resultado_exemplar():
    """Deve classificar como SUPERVISOR EXEMPLAR com todos os acertos."""
    assert calcular_resultado(120, 0, 8) == "SUPERVISOR EXEMPLAR"


def test_resultado_cega():
    """Deve classificar como CONFIANÇA CEGA DETECTADA com muitos erros."""
    assert calcular_resultado(0, 7, 8) == "CONFIANÇA CEGA DETECTADA"


def test_limitar_valor_abaixo():
    """Deve retornar o mínimo quando o valor estiver abaixo."""
    assert limitar_valor(-5, 0, 100) == 0


def test_limitar_valor_acima():
    """Deve retornar o máximo quando o valor estiver acima."""
    assert limitar_valor(150, 0, 100) == 100


def test_limitar_valor_no_intervalo():
    """Deve manter o valor quando ele estiver dentro do intervalo."""
    assert limitar_valor(50, 0, 100) == 50


def test_jogador_perdeu_com_tres_erros():
    """Deve indicar derrota com 3 erros."""
    assert jogador_perdeu(3) is True


def test_jogador_nao_perdeu():
    """Não deve indicar derrota com menos de 3 erros."""
    assert jogador_perdeu(2) is False
