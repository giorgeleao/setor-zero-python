# -*- coding: utf-8 -*-
"""Fase 33 — Eliminar repetições com conjuntos set()."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "alertas": ["A1", "B2", "A1", "C3", "B2"]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Converta alertas em conjunto usando set(alertas) e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "alertas": ["A1", "B2", "A1", "C3", "B2"]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba a quantidade de alertas únicos com print(len(set(alertas)))."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 33,
    "titulo": "Filtro de Duplicatas",
    "conceito_logica": "Remover itens repetidos usando set()",
    "boas_vindas_aria": "Fase 33: conjuntos (set) guardam apenas valores únicos automaticamente.",
    "missoes": [
        {
            "titulo": "Obter códigos únicos com set()",
            "objetivo": "Use print(set(alertas)) para eliminar códigos repetidos.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A estrutura set(lista) cria um conjunto sem elementos duplicados."]},
                {"titulo": "História e contexto", "paragrafos": ["O sensor enviou alertas repetidos: [\"A1\", \"B2\", \"A1\", \"C3\", \"B2\"]."]},
                {"titulo": "Exemplo neutro", "exemplo": 'nums = [1, 2, 2, 3]\nprint(set(nums))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Transforme alertas em set() e imprima com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Duplicatas removidas! Energia atual: {energia}.",
            "dicas": ["Use print(set(alertas))."],
        },
        {
            "titulo": "Contar ocorrências únicas com len(set())",
            "objetivo": "Use print(len(set(alertas))) para mostrar quantos alertas distintos existem.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Combinar len() com set() informa quantos elementos distintos há em uma coleção."]},
                {"titulo": "História e contexto", "paragrafos": ["Descubra quantos tipos distintos de alerta estão ativos em alertas."]},
                {"titulo": "Exemplo neutro", "exemplo": 'letras = ["x", "y", "x"]\nprint(len(set(letras)))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba a contagem de itens únicos de alertas usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Contagem única concluída! Energia atual: {energia}.",
            "dicas": ["Passe set(alertas) dentro de len(...)."],
        },
    ],
}