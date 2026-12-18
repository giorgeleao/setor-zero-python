# -*- coding: utf-8 -*-
"""Fase 477 — Ordenar identificadores por sufixo com key=lambda."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "rotas": ["R_C", "R_A", "R_B"],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba sorted(rotas, key=lambda r: r[-1]) com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "rotas": ["R_C", "R_A", "R_B"],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba [r[-1] for r in sorted(rotas, key=lambda r: r[-1])] com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 477,
    "titulo": "Chave de Sufixo",
    "conceito_logica": "Ordenar strings pelo último caractere usando key=lambda r: r[-1]",
    "boas_vindas_aria": "Fase 477: ordenar por r[-1] agrupa as rotas pela letra final do código.",
    "missoes": [
        {
            "titulo": "Ordenar rotas pelo último caractere com key=lambda",
            "objetivo": "Use print(sorted(rotas, key=lambda r: r[-1])) para exibir as rotas ordenadas.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A chave key=lambda r: r[-1] instrui sorted() a comparar apenas o final de cada código."]},
                {"titulo": "História e contexto", "paragrafos": ["Ordene rotas = [\"R_C\", \"R_A\", \"R_B\"] pelo último caractere."]},
                {"titulo": "Exemplo neutro", "exemplo": 'xs = ["X_2", "X_1"]\nprint(sorted(xs, key=lambda s: s[-1]))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sorted(rotas, key=lambda r: r[-1]) usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Rotas ordenadas por sufixo! Energia atual: {energia}.",
            "dicas": ["Escreva print(sorted(rotas, key=lambda r: r[-1]))."],
        },
        {
            "titulo": "Exibir a sequência de sufixos após a ordenação",
            "objetivo": "Use print([r[-1] for r in sorted(rotas, key=lambda r: r[-1])]) para exibir os sufixos.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Extrair r[-1] da lista ordenada confirma a ordem dos sufixos."]},
                {"titulo": "História e contexto", "paragrafos": ["Mostre os últimos caracteres de rotas em ordem."]},
                {"titulo": "Exemplo neutro", "exemplo": 'xs = ["X_2", "X_1"]\nprint([s[-1] for s in sorted(xs, key=lambda s: s[-1])])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba [r[-1] for r in sorted(rotas, key=lambda r: r[-1])] usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Sufixos exibidos! Energia atual: {energia}.",
            "dicas": ["Escreva print([r[-1] for r in sorted(rotas, key=lambda r: r[-1])])."],
        },
    ],
}
