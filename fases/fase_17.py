# -*- coding: utf-8 -*-
"""Fase 17 - Os Dois Maiores Valores."""
import ast


def _tem_if(arvore):
    return any(isinstance(no, ast.If) for no in ast.walk(arvore))


def _verificar_m1(arvore, saida, env, ini):
    if not _tem_if(arvore):
        return "Usa if para comparar novo com maior1."
    if env.get("maior1") != 90 or env.get("maior2") != 70:
        return "Com maior1 = 70, maior2 = 50 e novo = 90: maior1 deve ir para 90 e maior2 para 70."
    if saida.strip() != "90 70":
        return "Exibe maior1 e maior2 com print(maior1, maior2)."
    return None


def _verificar_m2(arvore, saida, env, ini):
    if not _tem_if(arvore):
        return "Usa if / elif para verificar se novo entra no topo ou no segundo lugar."
    if env.get("maior1") != 95 or env.get("maior2") != 80:
        return "Com maior1 = 95, maior2 = 60 e novo = 80: maior1 continua 95 e maior2 vira 80."
    if saida.strip() != "95 80":
        return "Exibe maior1 e maior2 com print(maior1, maior2)."
    return None


FASE = {
    "numero": 17,
    "titulo": "Ranking de Potência",
    "boas_vindas_aria": "Agora o sistema vai acompanhar os dois maiores valores: o primeiro e o segundo lugar.",
    "missoes": [
        {
            "titulo": "Novo Primeiro Lugar",
            "objetivo": "Com maior1 = 70, maior2 = 50 e novo = 90: se novo > maior1, faz maior2 = maior1 e maior1 = novo; exibe maior1, maior2.",
            "secoes": [
                {
                    "titulo": "Empurrando o antigo líder",
                    "paragrafos": [
                        "Quando um valor supera o primeiro lugar, o antigo primeiro lugar passa a ser o segundo antes de atualizarmos o primeiro.",
                    ],
                    "exemplo": "m1 = 30\nm2 = 10\nn = 40\nif n > m1:\n    m2 = m1\n    m1 = n\nprint(m1, m2)",
                }
            ],
            "inicial": lambda ctx: {"energia": ctx["energia"], "maior1": 70, "maior2": 50, "novo": 90},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini["energia"] + 45,
            "sucesso": "Top 2 atualizado com o novo líder! Energia atual: {energia}.",
            "dicas": [
                "Dentro de if novo > maior1:, primeiro guarda maior2 = maior1.",
                "Em seguida, na mesma indentação, escreve maior1 = novo.",
                "Exibe print(maior1, maior2) ao final.",
            ],
        },
        {
            "titulo": "Novo Segundo Lugar",
            "objetivo": "Com maior1 = 95, maior2 = 60 e novo = 80: se novo > maior1 atualiza ambos; elif novo > maior2 atualiza maior2 = novo; exibe maior1, maior2.",
            "secoes": [
                {
                    "titulo": "Entrando apenas no segundo lugar",
                    "paragrafos": [
                        "Se novo não supera maior1, mas é maior que maior2, ele assume apenas o segundo lugar.",
                    ],
                    "exemplo": "m1 = 50\nm2 = 20\nn = 35\nif n > m1:\n    m2 = m1\n    m1 = n\nelif n > m2:\n    m2 = n\nprint(m1, m2)",
                }
            ],
            "inicial": lambda ctx: {"energia": ctx["energia"], "maior1": 95, "maior2": 60, "novo": 80},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini["energia"] + 45,
            "sucesso": "Segundo lugar ajustado no ranking! Energia atual: {energia}.",
            "dicas": [
                "Escreve if novo > maior1: com maior2 = maior1 e maior1 = novo.",
                "Usa elif novo > maior2: com maior2 = novo.",
                "Exibe print(maior1, maior2) no final.",
            ],
        },
    ],
}