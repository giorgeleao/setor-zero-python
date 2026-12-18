# -*- coding: utf-8 -*-
"""Fase 218 — Combinar três listas paralelas com zip()."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "ids": ["A", "B"],
        "x": [10, 20],
        "y": [5, 15],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Use print([(i, a + b) for i, a, b in zip(ids, x, y)]) para exibir o resultado."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "ids": ["A", "B"],
        "x": [10, 20],
        "y": [5, 15],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Calcule a soma total de a + b para i, a, b in zip(ids, x, y) com sum(...) e print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 218,
    "titulo": "Zip Triplo",
    "conceito_logica": "Parear três sequências com zip(a, b, c) e desempacotar três variáveis",
    "boas_vindas_aria": "Fase 218: zip() aceita três ou mais listas para alinhar identificadores e valores na mesma posição.",
    "missoes": [
        {
            "titulo": "Montar pares (i, a + b) com zip(ids, x, y)",
            "objetivo": "Use print([(i, a + b) for i, a, b in zip(ids, x, y)]) para exibir os pares.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Passar três listas para zip(ids, x, y) permite desempacotar i, a, b juntos em cada passo."]},
                {"titulo": "História e contexto", "paragrafos": ["Combine ids = [\"A\", \"B\"], x = [10, 20] e y = [5, 15] gerando (i, a + b)."]},
                {"titulo": "Exemplo neutro", "exemplo": 'c1 = ["k1", "k2"]\nv1 = [2, 4]\nv2 = [3, 6]\nprint([(k, n1 + n2) for k, n1, n2 in zip(c1, v1, v2)])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba [(i, a + b) for i, a, b in zip(ids, x, y)] com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Zip triplo executado com sucesso! Energia atual: {energia}.",
            "dicas": ["Escreva print([(i, a + b) for i, a, b in zip(ids, x, y)])."],
        },
        {
            "titulo": "Somar todos os valores a + b em zip(ids, x, y)",
            "objetivo": "Use print(sum(a + b for _, a, b in zip(ids, x, y))) para exibir a soma total.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Usar _ para o identificador ignora a chave e soma apenas a + b em sum()."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule a soma total de a + b ao percorrer ids, x e y juntos."]},
                {"titulo": "Exemplo neutro", "exemplo": 'c1 = ["k1", "k2"]\nv1 = [2, 4]\nv2 = [3, 6]\nprint(sum(n1 + n2 for _, n1, n2 in zip(c1, v1, v2)))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sum(a + b for _, a, b in zip(ids, x, y)) com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Soma do zip triplo calculada! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(a + b for _, a, b in zip(ids, x, y)))."],
        },
    ],
}
