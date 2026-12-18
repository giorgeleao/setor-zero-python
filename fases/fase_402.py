# -*- coding: utf-8 -*-
"""Fase 402 — Calcular mediana de lista numérica em função."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "amostras": [90, 20, 50, 80, 40]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina mediana(xs) com ord = sorted(xs) retornando ord[len(ord)//2], chame e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "amostras": [90, 20, 50, 80, 40]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba sorted(amostras) com print() para conferir a ordenação."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 402,
    "titulo": "Centro da Série",
    "conceito_logica": "Ordenar lista e extrair elemento central com len(ord) // 2 em função",
    "boas_vindas_aria": "Fase 402: mediana() resiste a picos isolados que distorcem a média.",
    "missoes": [
        {
            "titulo": "Criar mediana(xs) e calcular sobre amostras",
            "objetivo": "Defina mediana(xs) com ord = sorted(xs) retornando ord[len(ord) // 2], chame e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Ordenar com sorted(xs) e acessar ord[len(ord) // 2] encontra o valor central de listas ímpares."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule a mediana de amostras = [90, 20, 50, 80, 40]."]},
                {"titulo": "Exemplo neutro", "exemplo": "def med(vs):\n    s = sorted(vs)\n    return s[len(s) // 2]\n\nprint(med([30, 10, 20]))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina mediana(xs), chame e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Mediana calculada! Energia atual: {energia}.",
            "dicas": ["Faça ord = sorted(xs), retorne ord[len(ord) // 2] e chame print(mediana(amostras))."],
        },
        {
            "titulo": "Exibir amostras ordenadas com sorted(amostras)",
            "objetivo": "Use print(sorted(amostras)) para exibir a sequência ordenada.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Conferir sorted(amostras) ajuda a validar visualmente qual elemento ficou no centro."]},
                {"titulo": "História e contexto", "paragrafos": ["Mostre amostras em ordem crescente."]},
                {"titulo": "Exemplo neutro", "exemplo": "xs = [30, 10, 20]\nprint(sorted(xs))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sorted(amostras) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Sequência ordenada exibida! Energia atual: {energia}.",
            "dicas": ["Escreva print(sorted(amostras))."],
        },
    ],
}
