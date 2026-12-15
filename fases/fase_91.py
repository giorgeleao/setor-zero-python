# -*- coding: utf-8 -*-
"""Fase 91 — Usar índice com enumerate() para localizar posições que atendem a uma regra."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "cargas": [30, 85, 45, 92]}


def _ver_m1(arvore, saida, env, ini):
    linhas = [ln for ln in saida.splitlines() if ln.strip()]
    if len(linhas) < 2:
        return "Percorra enumerate(cargas) com if valor > 80: e exiba os índices com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "cargas": [30, 85, 45, 92]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Monte uma lista com os índices onde carga > 80 e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 91,
    "titulo": "Mapa de Índices",
    "conceito_logica": "Combinar enumerate() com condições para registrar posições relevantes",
    "boas_vindas_aria": "Fase 91: enumerate() ajuda a descobrir em quais posições da lista ocorrem valores de destaque.",
    "missoes": [
        {
            "titulo": "Exibir posições com carga acima de 80",
            "objetivo": "Use for idx, val in enumerate(cargas): com if val > 80: e exiba idx com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Usar enumerate() dentro de um for permite testar o valor e imprimir o índice exato onde ele aparece."]},
                {"titulo": "História e contexto", "paragrafos": ["A lista cargas tem [30, 85, 45, 92]. Encontre os índices dos valores maiores que 80."]},
                {"titulo": "Exemplo neutro", "exemplo": "vals = [5, 20, 8, 30]\nfor i, v in enumerate(vals):\n    if v > 15:\n        print(i)"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Percorra enumerate(cargas) e imprima os índices onde val > 80 com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Posições críticas exibidas! Energia atual: {energia}.",
            "dicas": ["Use for idx, val in enumerate(cargas): e teste if val > 80:."],
        },
        {
            "titulo": "Guardar índices em nova lista",
            "objetivo": "Use [i for i, v in enumerate(cargas) if v > 80] e exiba a lista de índices com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["List comprehension com enumerate() cria diretamente a lista de índices que atendem a uma condição."]},
                {"titulo": "História e contexto", "paragrafos": ["Reúna em uma lista todos os índices de cargas que ultrapassam 80."]},
                {"titulo": "Exemplo neutro", "exemplo": "vals = [5, 20, 8, 30]\npos = [i for i, v in enumerate(vals) if v > 15]\nprint(pos)"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Gere a lista de índices onde carga > 80 e imprima com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Lista de índices montada! Energia atual: {energia}.",
            "dicas": ["Use [i for i, v in enumerate(cargas) if v > 80] dentro de print()."],
        },
    ],
}