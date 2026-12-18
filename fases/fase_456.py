# -*- coding: utf-8 -*-
"""Fase 456 — Detectar ocorrência de falha crítica com any()."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "estados": ["OK", "OK", "CRIT", "OK"]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba any(e == 'CRIT' for e in estados) com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "estados": ["OK", "OK", "CRIT", "OK"]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba [i for i, e in enumerate(estados) if e == 'CRIT'] com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 456,
    "titulo": "Radar Crítico",
    "conceito_logica": "Verificar presença de ao menos um evento crítico com any()",
    "boas_vindas_aria": "Fase 456: any() dispara o aviso assim que encontra um estado 'CRIT'.",
    "missoes": [
        {
            "titulo": "Verificar se existe algum estado 'CRIT' com any()",
            "objetivo": "Use print(any(e == \"CRIT\" for e in estados)) para exibir True.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A função any() retorna True se pelo menos uma condição for satisfeita."]},
                {"titulo": "História e contexto", "paragrafos": ["Verifique se há algum 'CRIT' em estados."]},
                {"titulo": "Exemplo neutro", "exemplo": 'xs = ["OK", "ERR"]\nprint(any(x == "ERR" for x in xs))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba any(e == \"CRIT\" for e in estados) usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Alerta crítico detectado! Energia atual: {energia}.",
            "dicas": ["Escreva print(any(e == \"CRIT\" for e in estados))."],
        },
        {
            "titulo": "Listar os índices onde o estado é 'CRIT'",
            "objetivo": "Use print([i for i, e in enumerate(estados) if e == \"CRIT\"]) para exibir os índices.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Combinar enumerate() e filtro aponta exatamente onde ocorreu a falha."]},
                {"titulo": "História e contexto", "paragrafos": ["Encontre os índices de 'CRIT' em estados."]},
                {"titulo": "Exemplo neutro", "exemplo": 'xs = ["OK", "ERR", "OK"]\nprint([i for i, x in enumerate(xs) if x == "ERR"])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba [i for i, e in enumerate(estados) if e == \"CRIT\"] usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Posições críticas localizadas! Energia atual: {energia}.",
            "dicas": ["Escreva print([i for i, e in enumerate(estados) if e == \"CRIT\"])."],
        },
    ],
}
