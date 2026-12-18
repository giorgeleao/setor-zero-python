# -*- coding: utf-8 -*-
"""Fase 318 — Filtrar elementos acima da média por meio de função."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "valores": [20, 50, 80, 10]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina acima_media(xs) retornando [x for x in xs if x > sum(xs) / len(xs)], chame e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "valores": [20, 50, 80, 10]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba len(acima_media(valores)) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 318,
    "titulo": "Acima da Média",
    "conceito_logica": "Comparar elementos contra sum(xs) / len(xs) dentro de função",
    "boas_vindas_aria": "Fase 318: acima_media() destaca apenas as leituras que superam a média do lote.",
    "missoes": [
        {
            "titulo": "Criar acima_media(xs) e filtrar valores",
            "objetivo": "Defina acima_media(xs) retornando [x for x in xs if x > sum(xs) / len(xs)], chame com valores e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Calcular sum(xs) / len(xs) dentro da compreensão filtra apenas os itens estritamente maiores que a média."]},
                {"titulo": "História e contexto", "paragrafos": ["Selecione de valores = [20, 50, 80, 10] os itens acima da média."]},
                {"titulo": "Exemplo neutro", "exemplo": "def altos(ns):\n    med = sum(ns) / len(ns)\n    return [n for n in ns if n > med]\n\nprint(altos([10, 20, 30]))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina acima_media(xs), chame com valores e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Valores acima da média filtrados! Energia atual: {energia}.",
            "dicas": ["Retorne [x for x in xs if x > sum(xs) / len(xs)] e chame print(acima_media(valores))."],
        },
        {
            "titulo": "Contar quantos itens estão em acima_media(valores)",
            "objetivo": "Use print(len(acima_media(valores))) para exibir a contagem.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Aplicar len() sobre acima_media(valores) conta quantos registros superaram a média."]},
                {"titulo": "História e contexto", "paragrafos": ["Informe quantos valores estão acima da média."]},
                {"titulo": "Exemplo neutro", "exemplo": "def altos(ns):\n    med = sum(ns) / len(ns)\n    return [n for n in ns if n > med]\n\nprint(len(altos([10, 20, 30])))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba len(acima_media(valores)) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Quantidade acima da média exibida! Energia atual: {energia}.",
            "dicas": ["Escreva print(len(acima_media(valores)))."],
        },
    ],
}
