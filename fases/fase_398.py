# -*- coding: utf-8 -*-
"""Fase 398 — Calcular variação percentual entre dois valores em função."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "anterior": 80, "atual": 100}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina variacao_pct(ant, atu) retornando round(((atu - ant) / ant) * 100, 1), chame e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "anterior": 80, "atual": 100}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba variacao_pct(anterior, atual) > 0 com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 398,
    "titulo": "Variação de Ciclo",
    "conceito_logica": "Medir crescimento ou queda percentual entre ciclos em função",
    "boas_vindas_aria": "Fase 398: variacao_pct() resume o ganho ou perda frente ao ciclo anterior.",
    "missoes": [
        {
            "titulo": "Criar variacao_pct(ant, atu) e calcular de 80 para 100",
            "objetivo": "Defina variacao_pct(ant, atu) retornando round(((atu - ant) / ant) * 100, 1), chame e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A fórmula ((atu - ant) / ant) * 100 mede a variação relativa em porcentagem."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule a variação percentual de anterior = 80 para atual = 100."]},
                {"titulo": "Exemplo neutro", "exemplo": "def var_pct(a, b):\n    return round(((b - a) / a) * 100, 1)\n\nprint(var_pct(50, 75))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina variacao_pct(ant, atu), chame e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Variação percentual calculada! Energia atual: {energia}.",
            "dicas": ["Retorne round(((atu - ant) / ant) * 100, 1) e chame print(variacao_pct(anterior, atual))."],
        },
        {
            "titulo": "Verificar se houve alta com variacao_pct(anterior, atual) > 0",
            "objetivo": "Use print(variacao_pct(anterior, atual) > 0) para exibir True ou False.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Testar > 0 confirma se o ciclo encerrou acima do patamar anterior."]},
                {"titulo": "História e contexto", "paragrafos": ["Verifique se a variação percentual foi positiva."]},
                {"titulo": "Exemplo neutro", "exemplo": "def var_pct(a, b):\n    return round(((b - a) / a) * 100, 1)\n\nprint(var_pct(50, 40) > 0)"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba variacao_pct(anterior, atual) > 0 usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Sentido da variação confirmado! Energia atual: {energia}.",
            "dicas": ["Escreva print(variacao_pct(anterior, atual) > 0)."],
        },
    ],
}
