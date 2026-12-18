# -*- coding: utf-8 -*-
"""Fase 319 — Classificar valores em dicionário com dict comprehension condicional."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "cargas": {"N1": 90, "N2": 40, "N3": 75},
        "corte": 70,
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Crie {k: ('OK' if v >= corte else 'BAIXO') for k, v in cargas.items()} e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "cargas": {"N1": 90, "N2": 40, "N3": 75},
        "corte": 70,
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Conte quantos itens ficam 'OK' com sum(1 for v in cargas.values() if v >= corte) e print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 319,
    "titulo": "Mapa de Status",
    "conceito_logica": "Rotular valores em dicionário usando expressão condicional na dict comprehension",
    "boas_vindas_aria": "Fase 319: dict comprehension com if/else gera um mapa de status pronto para o painel.",
    "missoes": [
        {
            "titulo": "Classificar cada carga como 'OK' ou 'BAIXO' em dicionário",
            "objetivo": "Use print({k: (\"OK\" if v >= corte else \"BAIXO\") for k, v in cargas.items()}) para exibir o mapa.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A expressão (\"OK\" if v >= corte else \"BAIXO\") rotula cada chave conforme o limiar."]},
                {"titulo": "História e contexto", "paragrafos": ["Classifique cargas frente a corte = 70."]},
                {"titulo": "Exemplo neutro", "exemplo": 'd = {"A": 80, "B": 20}\nprint({k: ("ALTO" if v >= 50 else "BAIXO") for k, v in d.items()})'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba o mapa de status usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Mapa de status gerado! Energia atual: {energia}.",
            "dicas": ["Escreva print({k: (\"OK\" if v >= corte else \"BAIXO\") for k, v in cargas.items()})."],
        },
        {
            "titulo": "Contar quantas cargas estão 'OK' (>= corte)",
            "objetivo": "Use print(sum(1 for v in cargas.values() if v >= corte)) para exibir a contagem.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Contar v >= corte em cargas.values() resume quantos nodos estão dentro do padrão."]},
                {"titulo": "História e contexto", "paragrafos": ["Informe quantas cargas atingiram corte = 70."]},
                {"titulo": "Exemplo neutro", "exemplo": 'd = {"A": 80, "B": 20}\nprint(sum(1 for v in d.values() if v >= 50))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sum(1 for v in cargas.values() if v >= corte) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Quantidade de cargas OK exibida! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(1 for v in cargas.values() if v >= corte))."],
        },
    ],
}
