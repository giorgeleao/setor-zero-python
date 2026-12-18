# -*- coding: utf-8 -*-
"""Fase 335 — Ajustar valores com bônus condicional dentro de função."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "pts": 85, "bonus": 15, "corte": 80}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina ajustar(pts, bonus, corte) retornando pts + bonus if pts >= corte else pts, chame e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "pts": 60, "bonus": 15, "corte": 80}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Chame ajustar(pts, bonus, corte) com pts=60 e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 335,
    "titulo": "Bônus Condicional",
    "conceito_logica": "Aplicar expressão condicional ternária em função de ajuste",
    "boas_vindas_aria": "Fase 335: ajustar() concede bônus apenas quando pts atinge o corte.",
    "missoes": [
        {
            "titulo": "Criar ajustar(pts, bonus, corte) e testar pts=85",
            "objetivo": "Defina ajustar(pts, bonus, corte) retornando pts + bonus if pts >= corte else pts, chame e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A expressão pts + bonus if pts >= corte else pts aplica o bônus apenas acima do corte."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule o ajuste para pts = 85, bonus = 15 e corte = 80."]},
                {"titulo": "Exemplo neutro", "exemplo": "def calc(v, b, lim):\n    return v + b if v >= lim else v\n\nprint(calc(50, 10, 40))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina ajustar(pts, bonus, corte), chame e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Ajuste com bônus calculado! Energia atual: {energia}.",
            "dicas": ["Retorne pts + bonus if pts >= corte else pts e chame print(ajustar(pts, bonus, corte))."],
        },
        {
            "titulo": "Testar ajustar(pts, bonus, corte) quando pts (60) fica abaixo de 80",
            "objetivo": "Use print(ajustar(pts, bonus, corte)) para exibir o valor sem bônus.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Quando pts está abaixo do corte, o ramo else devolve o valor original sem bônus."]},
                {"titulo": "História e contexto", "paragrafos": ["Confirme o resultado para pts = 60, bonus = 15 e corte = 80."]},
                {"titulo": "Exemplo neutro", "exemplo": "def calc(v, b, lim):\n    return v + b if v >= lim else v\n\nprint(calc(20, 10, 40))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba ajustar(pts, bonus, corte) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Caso sem bônus validado! Energia atual: {energia}.",
            "dicas": ["Escreva print(ajustar(pts, bonus, corte))."],
        },
    ],
}
