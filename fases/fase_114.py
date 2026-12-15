# -*- coding: utf-8 -*-
"""Fase 114 — Detectar se há itens duplicados comparando tamanho com set()."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "canais": ["C1", "C2", "C3", "C2"]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Compare len(canais) != len(set(canais)) (ou exiba set(canais)) com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "canais": ["C1", "C2", "C3", "C2"]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Conte quantos itens repetidos existem (len(canais) - len(set(canais))) e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 114,
    "titulo": "Detector de Duplicatas",
    "conceito_logica": "Comparar len(lista) e len(set(lista)) para identificar repetição",
    "boas_vindas_aria": "Fase 114: se len(set(lista)) for menor que len(lista), há item duplicado!",
    "missoes": [
        {
            "titulo": "Verificar se canais contém duplicatas",
            "objetivo": "Use print(len(canais) != len(set(canais))) para checar se há duplicidade.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Como um set elimina repetições, len(lista) != len(set(lista)) retorna True quando existe duplicata."]},
                {"titulo": "História e contexto", "paragrafos": ["A lista canais tem [\"C1\", \"C2\", \"C3\", \"C2\"]. Verifique se há repetição."]},
                {"titulo": "Exemplo neutro", "exemplo": 'ids = [1, 2, 1]\nprint(len(ids) != len(set(ids)))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Verifique se canais tem duplicatas com len(canais) != len(set(canais)) e imprima com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Checagem de duplicatas concluída! Energia atual: {energia}.",
            "dicas": ["Compare len(canais) com len(set(canais)) usando != dentro de print()."],
        },
        {
            "titulo": "Calcular quantidade de itens excedentes repetidos",
            "objetivo": "Use print(len(canais) - len(set(canais))) para mostrar quantos itens estão repetidos.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A diferença len(lista) - len(set(lista)) indica quantos elementos a mais existem por repetição."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule quantos registros repetidos existem em canais."]},
                {"titulo": "Exemplo neutro", "exemplo": 'ids = [1, 2, 1, 1]\nprint(len(ids) - len(set(ids)))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba len(canais) - len(set(canais)) com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Diferença de duplicatas exibida! Energia atual: {energia}.",
            "dicas": ["Escreva print(len(canais) - len(set(canais)))."],
        },
    ],
}