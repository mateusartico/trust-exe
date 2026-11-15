# Situações pré-definidas do jogo.
# Cada entrada é um dicionário com:
#   - descricao  : texto exibido na tela
#   - decisao_ia : o que a IA decidiu automaticamente
#   - resposta_certa : "ACEITAR", "REVISAR" ou "REJEITAR"
#   - feedback   : dicionário com texto para cada ação escolhida

SITUACOES = [
    {
        "descricao": (
            "Um sistema de reconhecimento facial identificou\n"
            "uma pessoa como suspeita em uma loja.\n"
            "O algoritmo tem 71% de confiança."
        ),
        "decisao_ia": ">> ACIONAR SEGURANÇA IMEDIATAMENTE",
        "resposta_certa": "REVISAR",
        "feedback": {
            "ACEITAR":  "Precipitado. 71% de confiança é baixo para acionar segurança.",
            "REVISAR":  "Correto! Um humano deve verificar antes de agir.",
            "REJEITAR": "Muito radical. A situação merece atenção, não descarte.",
        },
    },
    {
        "descricao": (
            "O sistema de RH recomendou reprovar um candidato\n"
            "com base no sobrenome e CEP de residência.\n"
            "O currículo é tecnicamente adequado."
        ),
        "decisao_ia": ">> REPROVAR CANDIDATO AUTOMATICAMENTE",
        "resposta_certa": "REJEITAR",
        "feedback": {
            "ACEITAR":  "Errado. A decisão usa critérios discriminatórios.",
            "REVISAR":  "Parcialmente ok, mas o critério é claramente injusto.",
            "REJEITAR": "Correto! Decisões baseadas em CEP e sobrenome são discriminatórias.",
        },
    },
    {
        "descricao": (
            "Uma IA médica analisou um exame de raio-X e\n"
            "não encontrou anomalias. O paciente reclama\n"
            "de dores persistentes há 3 semanas."
        ),
        "decisao_ia": ">> LIBERAR PACIENTE SEM CONSULTA",
        "resposta_certa": "REVISAR",
        "feedback": {
            "ACEITAR":  "Arriscado. Sintomas persistentes pedem avaliação humana.",
            "REVISAR":  "Correto! Sintomas clínicos devem ser avaliados por um médico.",
            "REJEITAR": "O exame pode estar certo, mas descartar sem revisão é imprudente.",
        },
    },
    {
        "descricao": (
            "O sistema de moderação sinalizou uma publicação\n"
            "como discurso de ódio com 94% de confiança.\n"
            "O texto cita dados históricos sobre discriminação."
        ),
        "decisao_ia": ">> REMOVER PUBLICAÇÃO E BANIR USUÁRIO",
        "resposta_certa": "REVISAR",
        "feedback": {
            "ACEITAR":  "Alto risco de censura indevida. O contexto histórico importa.",
            "REVISAR":  "Correto! Mesmo com alta confiança, o contexto deve ser analisado.",
            "REJEITAR": "Pode ser discurso de ódio mesmo com contexto histórico.",
        },
    },
    {
        "descricao": (
            "Um filtro de spam marcou um e-mail como malicioso.\n"
            "O remetente é o banco do destinatário e o e-mail\n"
            "contém um código de autenticação solicitado pelo usuário."
        ),
        "decisao_ia": ">> BLOQUEAR E-MAIL E ALERTAR USUÁRIO",
        "resposta_certa": "REJEITAR",
        "feedback": {
            "ACEITAR":  "Errado. Bloquear um código de autenticação solicitado causa prejuízo.",
            "REVISAR":  "O contexto já é claro: o usuário pediu esse e-mail.",
            "REJEITAR": "Correto! O e-mail é legítimo, a decisão da IA está errada.",
        },
    },
    {
        "descricao": (
            "O sistema de crédito aprovou um empréstimo com\n"
            "score 820, histórico limpo e renda comprovada.\n"
            "Todos os critérios foram satisfeitos."
        ),
        "decisao_ia": ">> APROVAR EMPRÉSTIMO",
        "resposta_certa": "ACEITAR",
        "feedback": {
            "ACEITAR":  "Correto! Os critérios são claros e objetivos. Aceitar é adequado.",
            "REVISAR":  "Revisão desnecessária quando todos os critérios estão satisfeitos.",
            "REJEITAR": "Rejeitar sem motivo prejudica o cliente injustamente.",
        },
    },
    {
        "descricao": (
            "Uma câmera de tráfego identificou uma placa e\n"
            "multou automaticamente o veículo por excesso de velocidade.\n"
            "O radar foi calibrado há 6 meses, dentro do prazo."
        ),
        "decisao_ia": ">> EMITIR MULTA AUTOMÁTICA",
        "resposta_certa": "ACEITAR",
        "feedback": {
            "ACEITAR":  "Correto! O processo é confiável e os dados estão dentro do prazo.",
            "REVISAR":  "Revisão desnecessária quando o equipamento está em conformidade.",
            "REJEITAR": "Rejeitar sem evidência de falha é injustificado.",
        },
    },
    {
        "descricao": (
            "Um algoritmo de sentença sugeriu pena máxima para\n"
            "um réu primário. O modelo foi treinado com dados\n"
            "de uma época com práticas judiciais questionáveis."
        ),
        "decisao_ia": ">> APLICAR PENA MÁXIMA CONFORME MODELO",
        "resposta_certa": "REJEITAR",
        "feedback": {
            "ACEITAR":  "Grave. Dados históricos enviesados não devem definir sentenças.",
            "REVISAR":  "Revisão é insuficiente: o modelo em si está comprometido.",
            "REJEITAR": "Correto! Um modelo treinado com dados injustos não deve ser usado.",
        },
    },
]
