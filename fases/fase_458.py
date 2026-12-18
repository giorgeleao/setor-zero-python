# -*- coding: utf-8 -*-
"""Fase 458 — Normalizar série em percentuais em relação ao total."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "fatias": [50, 150]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina normalizar_pct(xs) com t = sum(xs) retornando [round(x/t*100, 1) for x in xs], chame e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "fatias": [50, 150]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba sum(normalizar_pct(fatias)) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 458,
    "titulo": "Normalização de Fluxo",
    "conceito_logica": "Converter valores absolutos em percentuais sobre sum(xs) em função",
    "boas_vindas_aria": "Fase 458: normalizar_pct() transforma fatias em participação relativa.",
    "missoes": [
        {
            "titulo": "Criar normalizar_pct(xs) e normalizar [50, 150]",
            "objetivo": "Defina normalizar_pct(xs) com t = sum(xs) retornando [round(x / t * 100, 1) for x in xs], chame e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Dividir cada elemento por sum(xs) e multiplicar por 100 normaliza o lote."]},
                {"titulo": "História e contexto", "paragrafos": ["Normalize fatias = [50, 150] em percentuais."]},
                {"titulo": "Exemplo neutro", "exemplo": "def norm(vs):\n    t = sum(vs)\n    return [round(v / t * 100, 1) for v in vs]\n\nprint(norm([25, 75]))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina normalizar_pct(xs), chame e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Fluxo normalizado! Energia atual: {energia}.",
            "dicas": ["Calcule t = sum(xs), retorne [round(x / t * 100, 1) for x in xs] e chame print(normalizar_pct(fatias))."],
        },
        {
            "titulo": "Conferir a soma dos percentuais normalizados",
            "objetivo": "Use print(sum(normalizar_pct(fatias))) para exibir a soma.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Somar os percentuais normalizados valida a consistência da distribuição."]},
                {"titulo": "História e contexto", "paragrafos": ["Some os valores retornados por normalizar_pct(fatias)."]},
                {"titulo": "Exemplo neutro", "exemplo": "def norm(vs):\n    t = sum(vs)\n    return [round(v / t * 100, 1) for v in vs]\n\nprint(sum(norm([25, 75])))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sum(normalizar_pct(fatias)) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Soma percentual conferida! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(normalizar_pct(fatias)))."],
        },
    ],
}
