# -*- coding: utf-8 -*-
"""Fase 312 — Converter sequências textuais para inteiros dentro de função."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "brutos": ["12", " 28 ", "40"]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina para_ints(xs) retornando [int(x.strip()) for x in xs], chame e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "brutos": ["12", " 28 ", "40"]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba sum(para_ints(brutos)) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 312,
    "titulo": "Parse Numérico",
    "conceito_logica": "Limpar espaços e converter strings para inteiros com função reutilizável",
    "boas_vindas_aria": "Fase 312: para_ints() remove espaços com .strip() antes de converter cada item com int().",
    "missoes": [
        {
            "titulo": "Criar para_ints(xs) e converter brutos para inteiros",
            "objetivo": "Defina para_ints(xs) retornando [int(x.strip()) for x in xs], chame com brutos e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Chamar .strip() antes de int() evita falhas quando há espaços ao redor do número."]},
                {"titulo": "História e contexto", "paragrafos": ["Converta brutos = [\"12\", \" 28 \", \"40\"] em inteiros."]},
                {"titulo": "Exemplo neutro", "exemplo": 'def nums(ls):\n    return [int(s.strip()) for s in ls]\n\nprint(nums([" 3 ", "7"]))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina para_ints(xs), chame com brutos e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Lista convertida para inteiros! Energia atual: {energia}.",
            "dicas": ["Retorne [int(x.strip()) for x in xs] e chame print(para_ints(brutos))."],
        },
        {
            "titulo": "Somar os valores convertidos com sum(para_ints(brutos))",
            "objetivo": "Use print(sum(para_ints(brutos))) para exibir a soma.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Após converter com para_ints(brutos), sum() soma os números sem erro de tipo."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule a soma dos valores convertidos de brutos."]},
                {"titulo": "Exemplo neutro", "exemplo": 'def nums(ls):\n    return [int(s.strip()) for s in ls]\n\nprint(sum(nums([" 3 ", "7"])))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sum(para_ints(brutos)) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Soma dos valores convertidos calculada! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(para_ints(brutos)))."],
        },
    ],
}
