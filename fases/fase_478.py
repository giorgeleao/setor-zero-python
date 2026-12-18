# -*- coding: utf-8 -*-
"""Fase 478 — Calcular mediana de sequência ímpar em função."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "amostras": [90, 20, 50, 80, 40]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina mediana(xs) com s = sorted(xs) retornando s[len(s)//2], chame e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "amostras": [90, 20, 50, 80, 40]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba sorted(amostras) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 478,
    "titulo": "Centro Estatístico",
    "conceito_logica": "Ordenar lista e acessar o elemento central com s[len(s) // 2]",
    "boas_vindas_aria": "Fase 478: mediana() encontra o valor central sem sofrer com extremos.",
    "missoes": [
        {
            "titulo": "Criar mediana(xs) e calcular sobre amostras",
            "objetivo": "Defina mediana(xs) com s = sorted(xs) retornando s[len(s) // 2], chame e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Em listas ordenadas de tamanho ímpar, len(s) // 2 aponta o centro exato."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule a mediana de amostras = [90, 20, 50, 80, 40]."]},
                {"titulo": "Exemplo neutro", "exemplo": "def med(vs):\n    s = sorted(vs)\n    return s[len(s) // 2]\n\nprint(med([30, 10, 20]))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina mediana(xs), chame e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Mediana calculada! Energia atual: {energia}.",
            "dicas": ["Faça s = sorted(xs), retorne s[len(s) // 2] e chame print(mediana(amostras))."],
        },
        {
            "titulo": "Exibir amostras ordenadas com sorted(amostras)",
            "objetivo": "Use print(sorted(amostras)) para conferir a ordenação.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Inspecionar sorted(amostras) confirma visualmente o valor do meio."]},
                {"titulo": "História e contexto", "paragrafos": ["Mostre amostras em ordem crescente."]},
                {"titulo": "Exemplo neutro", "exemplo": "vs = [30, 10, 20]\nprint(sorted(vs))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sorted(amostras) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Série ordenada exibida! Energia atual: {energia}.",
            "dicas": ["Escreva print(sorted(amostras))."],
        },
    ],
}
