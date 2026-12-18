# -*- coding: utf-8 -*-
"""Fase 449 — Aplicar filtro composto com 'and' em compreensão."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "valores": [15, 55, 85, 120, 72]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba [v for v in valores if v >= 50 and v <= 100] com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "valores": [15, 55, 85, 120, 72]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba len([v for v in valores if v >= 50 and v <= 100]) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 449,
    "titulo": "Janela Composta",
    "conceito_logica": "Combinar duas condições com 'and' em list comprehension",
    "boas_vindas_aria": "Fase 449: filtrar v >= 50 and v <= 100 isola a faixa nominal da Cidade 09.",
    "missoes": [
        {
            "titulo": "Filtrar valores entre 50 e 100 (inclusive)",
            "objetivo": "Use print([v for v in valores if v >= 50 and v <= 100]) para exibir os valores.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Combinar condições com and exige que ambos os limites sejam satisfeitos."]},
                {"titulo": "História e contexto", "paragrafos": ["Selecione os itens de valores que ficam entre 50 e 100."]},
                {"titulo": "Exemplo neutro", "exemplo": "xs = [5, 12, 25]\nprint([x for x in xs if x >= 10 and x <= 20])"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba [v for v in valores if v >= 50 and v <= 100] usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Janela nominal filtrada! Energia atual: {energia}.",
            "dicas": ["Escreva print([v for v in valores if v >= 50 and v <= 100])."],
        },
        {
            "titulo": "Contar quantos valores caíram na janela [50, 100]",
            "objetivo": "Use print(len([v for v in valores if v >= 50 and v <= 100])) para exibir o total.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Aplicar len() sobre a lista filtrada mede a densidade da faixa nominal."]},
                {"titulo": "História e contexto", "paragrafos": ["Informe quantos valores estão entre 50 e 100."]},
                {"titulo": "Exemplo neutro", "exemplo": "xs = [5, 12, 25]\nprint(len([x for x in xs if x >= 10 and x <= 20]))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba len([v for v in valores if v >= 50 and v <= 100]) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Contagem da janela exibida! Energia atual: {energia}.",
            "dicas": ["Escreva print(len([v for v in valores if v >= 50 and v <= 100]))."],
        },
    ],
}
