# -*- coding: utf-8 -*-
"""Fase 305 — Medir distância numérica com abs() dentro de função."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "leitura": 82, "alvo": 100}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina erro_abs(a, b) retornando abs(a - b), chame com leitura, alvo e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "leituras": [95, 110, 88], "alvo": 100}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba [erro_abs(x, alvo) for x in leituras] com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 305,
    "titulo": "Erro Absoluto",
    "conceito_logica": "Calcular distância não negativa entre leitura e alvo com abs()",
    "boas_vindas_aria": "Fase 305: abs(a - b) mede o afastamento em relação ao alvo sem sinal negativo.",
    "missoes": [
        {
            "titulo": "Criar erro_abs(a, b) retornando abs(a - b)",
            "objetivo": "Defina erro_abs(a, b) retornando abs(a - b), chame com leitura, alvo e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A função abs(a - b) sempre devolve um número maior ou igual a zero, útil para medir erro."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule o erro absoluto entre leitura = 82 e alvo = 100."]},
                {"titulo": "Exemplo neutro", "exemplo": "def dist(x, y):\n    return abs(x - y)\n\nprint(dist(12, 20))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina erro_abs(a, b), chame com leitura, alvo e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Erro absoluto calculado! Energia atual: {energia}.",
            "dicas": ["Retorne abs(a - b) e chame print(erro_abs(leitura, alvo))."],
        },
        {
            "titulo": "Calcular erro_abs(x, alvo) para todas as leituras",
            "objetivo": "Use print([erro_abs(x, alvo) for x in leituras]) para exibir os erros.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Aplicar erro_abs(x, alvo) na compreensão gera a lista de desvios em relação ao alvo."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule o erro absoluto de cada leitura em [95, 110, 88] frente a alvo = 100."]},
                {"titulo": "Exemplo neutro", "exemplo": "def dist(x, y):\n    return abs(x - y)\n\nxs = [8, 15]\nprint([dist(x, 10) for x in xs])"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba [erro_abs(x, alvo) for x in leituras] usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Lista de erros absolutos exibida! Energia atual: {energia}.",
            "dicas": ["Escreva print([erro_abs(x, alvo) for x in leituras])."],
        },
    ],
}
