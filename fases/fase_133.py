# -*- coding: utf-8 -*-
"""Fase 133 — Comparar duas listas de recursos com conjuntos."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "ativos": ["S1", "S2", "S3"],
        "autorizados": ["S2", "S3", "S4"],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Encontre os itens presentes em ambos usando set(ativos) & set(autorizados) e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "ativos": ["S1", "S2", "S3"],
        "autorizados": ["S2", "S3", "S4"],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Encontre os itens em ativos que não estão em autorizados com set(ativos) - set(autorizados) e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 133,
    "titulo": "Confronto de Listas",
    "conceito_logica": "Comparar listas convertendo para set e aplicando interseção (&) e diferença (-)",
    "boas_vindas_aria": "Fase 133: converter listas em conjuntos revela rapidamente o que coincide e o que sobra.",
    "missoes": [
        {
            "titulo": "Achar recursos ativos e autorizados ao mesmo tempo",
            "objetivo": "Use print(set(ativos) & set(autorizados)) para exibir a interseção.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A interseção (&) entre dois conjuntos retorna apenas os elementos presentes em ambos."]},
                {"titulo": "História e contexto", "paragrafos": ["Compare ativos = [\"S1\", \"S2\", \"S3\"] com autorizados = [\"S2\", \"S3\", \"S4\"]."]},
                {"titulo": "Exemplo neutro", "exemplo": 'a = ["x", "y"]\nb = ["y", "z"]\nprint(set(a) & set(b))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba set(ativos) & set(autorizados) usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Interseção de recursos obtida! Energia atual: {energia}.",
            "dicas": ["Escreva print(set(ativos) & set(autorizados))."],
        },
        {
            "titulo": "Achar recursos ativos fora da lista de autorizados",
            "objetivo": "Use print(set(ativos) - set(autorizados)) para exibir os itens exclusivos de ativos.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A diferença (-) entre conjuntos retorna o que existe no primeiro e não aparece no segundo."]},
                {"titulo": "História e contexto", "paragrafos": ["Identifique quais itens de ativos não constam em autorizados."]},
                {"titulo": "Exemplo neutro", "exemplo": 'a = ["x", "y"]\nb = ["y", "z"]\nprint(set(a) - set(b))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba set(ativos) - set(autorizados) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Diferença entre listas calculada! Energia atual: {energia}.",
            "dicas": ["Escreva print(set(ativos) - set(autorizados))."],
        },
    ],
}