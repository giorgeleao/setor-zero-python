# -*- coding: utf-8 -*-
"""Fase 401 — Filtrar comandos por prefixo e sufixo com .startswith() e .endswith()."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "comandos": ["CMD_INIT", "DBG_LOG", "CMD_SYNC", "CMD_END"],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba [c for c in comandos if c.startswith('CMD_')] com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "comandos": ["CMD_INIT", "DBG_LOG", "CMD_SYNC", "CMD_END"],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba [c for c in comandos if c.endswith('_END')] com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 401,
    "titulo": "Triagem de Prefixos",
    "conceito_logica": "Filtrar strings por início e fim usando .startswith() e .endswith()",
    "boas_vindas_aria": "Fase 401: na Cidade 09, .startswith('CMD_') separa instruções operacionais de ruído.",
    "missoes": [
        {
            "titulo": "Filtrar comandos que começam com 'CMD_'",
            "objetivo": "Use print([c for c in comandos if c.startswith(\"CMD_\")]) para exibir os comandos.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O método .startswith(\"CMD_\") identifica instruções que compartilham o mesmo prefixo."]},
                {"titulo": "História e contexto", "paragrafos": ["Selecione os itens de comandos que iniciam com 'CMD_'."]},
                {"titulo": "Exemplo neutro", "exemplo": 'xs = ["OP_1", "ERR_0", "OP_2"]\nprint([x for x in xs if x.startswith("OP_")])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba [c for c in comandos if c.startswith(\"CMD_\")] usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Comandos filtrados por prefixo! Energia atual: {energia}.",
            "dicas": ["Escreva print([c for c in comandos if c.startswith(\"CMD_\")])."],
        },
        {
            "titulo": "Filtrar comandos que terminam com '_END'",
            "objetivo": "Use print([c for c in comandos if c.endswith(\"_END\")]) para exibir os encerramentos.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O método .endswith(\"_END\") localiza marcadores finais de ciclo."]},
                {"titulo": "História e contexto", "paragrafos": ["Selecione os itens de comandos que terminam com '_END'."]},
                {"titulo": "Exemplo neutro", "exemplo": 'xs = ["A_OK", "B_END", "C_OK"]\nprint([x for x in xs if x.endswith("_END")])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba [c for c in comandos if c.endswith(\"_END\")] usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Marcadores finais localizados! Energia atual: {energia}.",
            "dicas": ["Escreva print([c for c in comandos if c.endswith(\"_END\")])."],
        },
    ],
}
