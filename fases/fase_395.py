# -*- coding: utf-8 -*-
"""Fase 395 — Validar positividade de listas com all() em função."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "leituras": [12, 5, 30]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina todos_positivos(xs) retornando all(x > 0 for x in xs), chame e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "leituras": [12, 0, 30]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Chame todos_positivos(leituras) com zero presente e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 395,
    "titulo": "Sinal Positivo",
    "conceito_logica": "Encapsular all(x > 0 for x in xs) em função de validação",
    "boas_vindas_aria": "Fase 395: todos_positivos() garante que nenhum canal está zerado ou negativo.",
    "missoes": [
        {
            "titulo": "Criar todos_positivos(xs) e testar leituras ([12, 5, 30])",
            "objetivo": "Defina todos_positivos(xs) retornando all(x > 0 for x in xs), chame e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A expressão all(x > 0 for x in xs) retorna True apenas se todos os valores forem estritamente positivos."]},
                {"titulo": "História e contexto", "paragrafos": ["Verifique se todas as leituras em [12, 5, 30] são > 0."]},
                {"titulo": "Exemplo neutro", "exemplo": "def pos(vs):\n    return all(v > 0 for v in vs)\n\nprint(pos([1, 2]))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina todos_positivos(xs), chame e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Positividade confirmada! Energia atual: {energia}.",
            "dicas": ["Retorne all(x > 0 for x in xs) e chame print(todos_positivos(leituras))."],
        },
        {
            "titulo": "Testar todos_positivos(leituras) quando há zero",
            "objetivo": "Use print(todos_positivos(leituras)) para exibir False.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Um único 0 ou valor negativo faz all(x > 0 for x in xs) retornar False."]},
                {"titulo": "História e contexto", "paragrafos": ["Confirme que [12, 0, 30] falha na validação de positividade."]},
                {"titulo": "Exemplo neutro", "exemplo": "def pos(vs):\n    return all(v > 0 for v in vs)\n\nprint(pos([1, 0]))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba todos_positivos(leituras) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Falha de positividade detectada! Energia atual: {energia}.",
            "dicas": ["Escreva print(todos_positivos(leituras))."],
        },
    ],
}
