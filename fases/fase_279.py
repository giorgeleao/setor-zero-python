# -*- coding: utf-8 -*-
"""Fase 279 — Aplicar regras condicionais de desconto por meio de função."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "valor": 150, "corte": 100, "desc": 20}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina aplicar_desc(v, corte, d) retornando v - d if v >= corte else v, chame e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "valores": [80, 120, 200], "corte": 100, "desc": 20}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Aplique aplicar_desc(v, corte, desc) a cada item de valores e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 279,
    "titulo": "Desconto Condicional",
    "conceito_logica": "Aplicar abatimento apenas quando valor >= corte usando função reutilizável",
    "boas_vindas_aria": "Fase 279: aplicar_desc() só abate quando o valor atinge o corte configurado.",
    "missoes": [
        {
            "titulo": "Criar aplicar_desc(v, corte, d) e aplicar em valor (150)",
            "objetivo": "Defina aplicar_desc(v, corte, d) retornando v - d if v >= corte else v, chame com valor, corte, desc e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Usar expressão condicional no return aplica o desconto apenas quando v >= corte."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule o valor final de valor = 150 com corte = 100 e desc = 20."]},
                {"titulo": "Exemplo neutro", "exemplo": "def abatimento(v, lim, d):\n    return v - d if v >= lim else v\n\nprint(abatimento(120, 100, 15))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina aplicar_desc(v, corte, d), chame com valor, corte, desc e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Desconto condicional aplicado! Energia atual: {energia}.",
            "dicas": ["Retorne v - d if v >= corte else v e chame print(aplicar_desc(valor, corte, desc))."],
        },
        {
            "titulo": "Aplicar aplicar_desc(v, corte, desc) a todos os itens de valores",
            "objetivo": "Use print([aplicar_desc(v, corte, desc) for v in valores]) para exibir a lista final.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Chamar aplicar_desc(v, corte, desc) dentro de uma compreensão padroniza o cálculo para todo o lote."]},
                {"titulo": "História e contexto", "paragrafos": ["Aplique a regra em valores = [80, 120, 200]."]},
                {"titulo": "Exemplo neutro", "exemplo": "def abatimento(v, lim, d):\n    return v - d if v >= lim else v\n\nxs = [50, 120]\nprint([abatimento(x, 100, 10) for x in xs])"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba [aplicar_desc(v, corte, desc) for v in valores] usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Lote com desconto condicional exibido! Energia atual: {energia}.",
            "dicas": ["Escreva print([aplicar_desc(v, corte, desc) for v in valores])."],
        },
    ],
}
