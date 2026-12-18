# -*- coding: utf-8 -*-
"""Fase 492 — Calcular percentual de conclusão acumulada em função."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "concluidas": 492, "total": 500}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina progresso_pct(feito, total) retornando round((feito / total) * 100, 1), chame e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "concluidas": 492, "total": 500}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba total - concluidas com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 492,
    "titulo": "Reta Final",
    "conceito_logica": "Medir progresso percentual e fases restantes em função",
    "boas_vindas_aria": "Fase 492: o Setor Zero já passa de 98% de conclusão!",
    "missoes": [
        {
            "titulo": "Criar progresso_pct(feito, total) e calcular 492 de 500",
            "objetivo": "Defina progresso_pct(feito, total) retornando round((feito / total) * 100, 1), chame e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Dividir feito por total e multiplicar por 100 exibe o avanço global."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule o progresso de concluidas = 492 em total = 500."]},
                {"titulo": "Exemplo neutro", "exemplo": "def pct(a, b):\n    return round((a / b) * 100, 1)\n\nprint(pct(98, 100))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina progresso_pct(feito, total), chame e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Progresso calculado! Energia atual: {energia}.",
            "dicas": ["Retorne round((feito / total) * 100, 1) e chame print(progresso_pct(concluidas, total))."],
        },
        {
            "titulo": "Exibir quantas fases restam com total - concluidas",
            "objetivo": "Use print(total - concluidas) para exibir as fases restantes.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Subtrair concluidas de total mostra exatamente o que falta para fechar."]},
                {"titulo": "História e contexto", "paragrafos": ["Mostre quantas fases restam até 500."]},
                {"titulo": "Exemplo neutro", "exemplo": "t, f = 100, 98\nprint(t - f)"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba total - concluidas usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Contagem regressiva exibida! Energia atual: {energia}.",
            "dicas": ["Escreva print(total - concluidas)."],
        },
    ],
}
