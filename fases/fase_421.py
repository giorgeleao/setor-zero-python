# -*- coding: utf-8 -*-
"""Fase 421 — Limpar e padronizar comandos em minúsculas com .strip().lower()."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "comandos": ["  PING ", "\tSYNC\n", "  CHECK  "],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba [c.strip().lower() for c in comandos] com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "comandos": ["  PING ", "\tSYNC\n", "  CHECK  "],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba ','.join(c.strip().lower() for c in comandos) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 421,
    "titulo": "Higienização de Comandos",
    "conceito_logica": "Remover espaços extras e normalizar caixa com .strip().lower()",
    "boas_vindas_aria": "Fase 421: limpar comandos evita falhas de comparação por espaços ou maiúsculas.",
    "missoes": [
        {
            "titulo": "Normalizar todos os comandos com .strip().lower()",
            "objetivo": "Use print([c.strip().lower() for c in comandos]) para exibir a lista limpa.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Encadear .strip().lower() remove bordas em branco e uniformiza o texto."]},
                {"titulo": "História e contexto", "paragrafos": ["Padronize os itens de comandos para minúsculas sem espaços."]},
                {"titulo": "Exemplo neutro", "exemplo": 'xs = ["  GO\\n", " STOP "]\nprint([x.strip().lower() for x in xs])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba [c.strip().lower() for c in comandos] usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Comandos higienizados! Energia atual: {energia}.",
            "dicas": ["Escreva print([c.strip().lower() for c in comandos])."],
        },
        {
            "titulo": "Unir comandos limpos separados por vírgula",
            "objetivo": "Use print(\",\".join(c.strip().lower() for c in comandos)) para exibir a linha.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Combinar \",\".join() com a expressão geradora monta uma linha CSV limpa."]},
                {"titulo": "História e contexto", "paragrafos": ["Junte os comandos limpos separados por ','."]},
                {"titulo": "Exemplo neutro", "exemplo": 'xs = ["  GO\\n", " STOP "]\nprint(",".join(x.strip().lower() for x in xs))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba \",\".join(c.strip().lower() for c in comandos) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Linha de comandos gerada! Energia atual: {energia}.",
            "dicas": ["Escreva print(\",\".join(c.strip().lower() for c in comandos))."],
        },
    ],
}
