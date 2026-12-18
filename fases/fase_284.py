# -*- coding: utf-8 -*-
"""Fase 284 — Garantir piso mínimo com max(valor, piso) em funções e listas."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "carga": 18, "piso": 25}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina aplicar_piso(val, piso) retornando max(val, piso), chame e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "leituras": [10, 40, 20, 50], "piso": 25}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba [max(x, piso) for x in leituras] com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 284,
    "titulo": "Piso de Reserva",
    "conceito_logica": "Aplicar limite inferior com max(valor, piso) em valores e sequências",
    "boas_vindas_aria": "Fase 284: max(val, piso) garante que nenhuma leitura fique abaixo da reserva mínima.",
    "missoes": [
        {
            "titulo": "Criar aplicar_piso(val, piso) e aplicar em carga (18)",
            "objetivo": "Defina aplicar_piso(val, piso) retornando max(val, piso), chame com carga, piso e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A função max(val, piso) eleva val para piso sempre que val estiver abaixo do mínimo."]},
                {"titulo": "História e contexto", "paragrafos": ["Aplique piso = 25 sobre carga = 18 usando função."]},
                {"titulo": "Exemplo neutro", "exemplo": "def base_min(n, min_v):\n    return max(n, min_v)\n\nprint(base_min(8, 15))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina aplicar_piso(val, piso), chame com carga, piso e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Piso aplicado por função! Energia atual: {energia}.",
            "dicas": ["Retorne max(val, piso) e chame print(aplicar_piso(carga, piso))."],
        },
        {
            "titulo": "Aplicar piso (25) a todas as leituras com compreensão",
            "objetivo": "Use print([max(x, piso) for x in leituras]) para exibir a lista ajustada.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Aplicar max(x, piso) na compreensão corrige todos os valores baixos de uma só vez."]},
                {"titulo": "História e contexto", "paragrafos": ["Ajuste leituras = [10, 40, 20, 50] para respeitar piso = 25."]},
                {"titulo": "Exemplo neutro", "exemplo": "xs = [5, 25, 12]\nprint([max(x, 15) for x in xs])"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba [max(x, piso) for x in leituras] usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Lista ajustada ao piso exibida! Energia atual: {energia}.",
            "dicas": ["Escreva print([max(x, piso) for x in leituras])."],
        },
    ],
}
