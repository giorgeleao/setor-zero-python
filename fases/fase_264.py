# -*- coding: utf-8 -*-
"""Fase 264 — Construir listas acumuladas com .append() em laços for."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "bases": [3, 5, 7], "fator": 10}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Monte saida_lista com .append(b * fator) em um laço for e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "bases": [3, 5, 7], "fator": 10}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Monte a lista escalada com .append(b * fator) e exiba a soma com sum(...) e print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 264,
    "titulo": "Acumulador em Lista",
    "conceito_logica": "Preencher uma nova lista passo a passo com .append() dentro de for",
    "boas_vindas_aria": "Fase 264: iniciar uma lista vazia e usar .append() torna explícita cada etapa de transformação.",
    "missoes": [
        {
            "titulo": "Escalar cada item de bases por fator (10) com .append()",
            "objetivo": "Crie res = [], use for b in bases: res.append(b * fator) e exiba print(res).",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Inicializar res = [] antes do laço e chamar res.append(b * fator) acumula cada valor transformado."]},
                {"titulo": "História e contexto", "paragrafos": ["Multiplique cada valor de bases = [3, 5, 7] por fator = 10 usando .append()."]},
                {"titulo": "Exemplo neutro", "exemplo": "xs = [2, 4]\nsaida = []\nfor x in xs:\n    saida.append(x * 3)\nprint(saida)"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Preencha res com .append(b * fator) e imprima res com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Lista escalada montada com .append()! Energia atual: {energia}.",
            "dicas": ["Crie res = [], faça res.append(b * fator) no laço e chame print(res)."],
        },
        {
            "titulo": "Somar a lista escalada montada com .append()",
            "objetivo": "Monte res com .append(b * fator) e exiba print(sum(res)).",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Depois de acumular os resultados em res, sum(res) calcula o total da lista."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule a soma de bases após multiplicar cada item por fator."]},
                {"titulo": "Exemplo neutro", "exemplo": "xs = [2, 4]\nsaida = []\nfor x in xs:\n    saida.append(x * 3)\nprint(sum(saida))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Monte res com .append(b * fator) e imprima sum(res) com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Soma da lista escalada calculada! Energia atual: {energia}.",
            "dicas": ["Monte res com .append(b * fator) e chame print(sum(res))."],
        },
    ],
}
