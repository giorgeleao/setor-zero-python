# -*- coding: utf-8 -*-
"""Fase 385 — Verificar subconjuntos com .issubset() em função."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "requeridos": {"N1", "N2"},
        "ativos": {"N1", "N2", "N3"},
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina cobertura_ok(req, atv) retornando req.issubset(atv), chame e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "requeridos": {"N1", "N4"},
        "ativos": {"N1", "N2", "N3"},
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Chame cobertura_ok(requeridos, ativos) com 'N4' ausente e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 385,
    "titulo": "Cobertura de Nodos",
    "conceito_logica": "Testar se um conjunto é subconjunto de outro com .issubset()",
    "boas_vindas_aria": "Fase 385: cobertura_ok() garante que todos os nodos obrigatórios estão ativos.",
    "missoes": [
        {
            "titulo": "Criar cobertura_ok(req, atv) e testar cobertura completa",
            "objetivo": "Defina cobertura_ok(req, atv) retornando req.issubset(atv), chame com requeridos, ativos e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O método req.issubset(atv) retorna True se todo elemento de req estiver em atv."]},
                {"titulo": "História e contexto", "paragrafos": ["Verifique se requeridos = {\"N1\", \"N2\"} está coberto por ativos."]},
                {"titulo": "Exemplo neutro", "exemplo": 'def cob(a, b):\n    return a.issubset(b)\n\nprint(cob({"X"}, {"X", "Y"}))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina cobertura_ok(req, atv), chame e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Cobertura completa confirmada! Energia atual: {energia}.",
            "dicas": ["Retorne req.issubset(atv) e chame print(cobertura_ok(requeridos, ativos))."],
        },
        {
            "titulo": "Testar cobertura_ok() quando falta o nodo 'N4'",
            "objetivo": "Use print(cobertura_ok(requeridos, ativos)) para exibir False.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Se algum item de req faltar em atv, .issubset() devolve False."]},
                {"titulo": "História e contexto", "paragrafos": ["Confirme que requeridos = {\"N1\", \"N4\"} não está coberto por ativos."]},
                {"titulo": "Exemplo neutro", "exemplo": 'def cob(a, b):\n    return a.issubset(b)\n\nprint(cob({"X", "Z"}, {"X", "Y"}))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba cobertura_ok(requeridos, ativos) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Lacuna de cobertura detectada! Energia atual: {energia}.",
            "dicas": ["Escreva print(cobertura_ok(requeridos, ativos))."],
        },
    ],
}
