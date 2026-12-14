# -*- coding: utf-8 -*-
"""Fase 27 — Percorrer chaves e valores de um dicionário com .items()."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "setores_kw": {"Norte": 60, "Sul": 85, "Leste": 40},
    }


def _ver_m1(arvore, saida, env, ini):
    linhas = [ln for ln in saida.splitlines() if ln.strip()]
    if len(linhas) < 2:
        return "Percorra setores_kw.items() com for e exiba cada par com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "setores_kw": {"Norte": 60, "Sul": 85, "Leste": 40},
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Percorra setores_kw.items() e filtre com if os valores acima de 50 exibindo com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 27,
    "titulo": "Mapa de Consumo",
    "conceito_logica": "Percorrer chaves e valores de dicionários com .items()",
    "boas_vindas_aria": "Fase 27: usando .items(), você lê a chave e o valor de cada entrada do dicionário.",
    "missoes": [
        {
            "titulo": "Listar todos os setores e cargas",
            "objetivo": "Use for nome, carga in setores_kw.items(): e exiba cada par com print().",
            "secoes": [
                {
                    "titulo": "O que você vai aprender",
                    "paragrafos": [
                        "O método .items() entrega cada par (chave, valor) de um dicionário dentro de um laço for.",
                    ],
                },
                {
                    "titulo": "História e contexto",
                    "paragrafos": [
                        "O dicionário setores_kw guarda {\"Norte\": 60, \"Sul\": 85, \"Leste\": 40}.",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "exemplo": 'estoque = {"Cabo": 4, "Fusivel": 9}\nfor peca, qtd in estoque.items():\n    print(f"{peca}: {qtd}")',
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Percorra setores_kw.items() com for e imprima cada setor e sua carga com print().",
                    ],
                },
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Mapa completo listado! Energia atual: {energia}.",
            "dicas": [
                "Use for chave, valor in setores_kw.items():.",
                "Exiba ambos usando print(f\"{chave}: {valor}\") ou print(chave, valor).",
            ],
        },
        {
            "titulo": "Destacar setores acima de 50 kW",
            "objetivo": "Percorra setores_kw.items() e use if carga > 50: para exibir apenas os setores acima de 50.",
            "secoes": [
                {
                    "titulo": "O que você vai aprender",
                    "paragrafos": [
                        "Você pode combinar .items() com um if interno para filtrar entradas de um dicionário pelo valor.",
                    ],
                },
                {
                    "titulo": "História e contexto",
                    "paragrafos": [
                        "A central quer visualizar apenas os setores em setores_kw com carga maior que 50.",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "exemplo": 'notas = {"Ana": 8, "Leo": 5}\nfor aluno, n in notas.items():\n    if n >= 7:\n        print(aluno)',
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Percorra setores_kw.items() e imprima com print() os que tiverem carga > 50.",
                    ],
                },
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Setores de alta carga filtrados! Energia atual: {energia}.",
            "dicas": [
                "Inside for nome, carga in setores_kw.items():, teste if carga > 50:.",
            ],
        },
    ],
}