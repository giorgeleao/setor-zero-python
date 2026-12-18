# -*- coding: utf-8 -*-
"""Fase 462 — Calcular ocupação percentual em função."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "usados": 36, "capacidade": 40}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina ocupacao_pct(usados, cap) retornando round((usados / cap) * 100, 1), chame e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "usados": 36, "capacidade": 40}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba capacidade - usados com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 462,
    "titulo": "Capacidade de Canal",
    "conceito_logica": "Medir ocupação percentual e folga disponível em função",
    "boas_vindas_aria": "Fase 462: ocupacao_pct() mostra o quanto da capacidade já está alocado.",
    "missoes": [
        {
            "titulo": "Criar ocupacao_pct(usados, cap) e calcular 36 de 40",
            "objetivo": "Defina ocupacao_pct(usados, cap) retornando round((usados / cap) * 100, 1), chame e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Dividir usados por cap e multiplicar por 100 mede a taxa de ocupação."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule a ocupação para usados = 36 e capacidade = 40."]},
                {"titulo": "Exemplo neutro", "exemplo": "def ocup(u, c):\n    return round((u / c) * 100, 1)\n\nprint(ocup(8, 10))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina ocupacao_pct(usados, cap), chame e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Ocupação calculada! Energia atual: {energia}.",
            "dicas": ["Retorne round((usados / cap) * 100, 1) e chame print(ocupacao_pct(usados, capacidade))."],
        },
        {
            "titulo": "Exibir a folga livre com capacidade - usados",
            "objetivo": "Use print(capacidade - usados) para exibir as vagas restantes.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A diferença capacidade - usados indica a margem ainda disponível."]},
                {"titulo": "História e contexto", "paragrafos": ["Mostre quantas unidades restam livres em capacidade = 40."]},
                {"titulo": "Exemplo neutro", "exemplo": "c, u = 10, 8\nprint(c - u)"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba capacidade - usados usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Folga disponível exibida! Energia atual: {energia}.",
            "dicas": ["Escreva print(capacidade - usados)."],
        },
    ],
}
