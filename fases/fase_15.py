# -*- coding: utf-8 -*-
"""Fase 15 — Acumular valores dentro de um laço for."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "cargas": [10, 20, 30]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Some os itens de cargas com um acumulador dentro de for e exiba o total com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "cargas": [10, 20, 30]}


def _ver_m2(arvore, saida, env, ini):
    linhas = [ln for ln in saida.splitlines() if ln.strip()]
    if len(linhas) < 2:
        return "Exiba cada valor ou soma parcial durante o laço for usando print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 15,
    "titulo": "Acumulador de Energia",
    "conceito_logica": "Somar valores ao longo de um laço for usando uma variável acumuladora",
    "boas_vindas_aria": "Fase 15: vamos usar uma variável acumuladora para somar valores dentro de um for.",
    "missoes": [
        {
            "titulo": "Somar lista cargas com acumulador",
            "objetivo": "Crie uma variável total = 0, some cada item de cargas com += dentro de for e exiba com print(total).",
            "secoes": [
                {
                    "titulo": "O que você vai aprender",
                    "paragrafos": [
                        "Um acumulador começa antes do laço (ex.: total = 0) e recebe cada item com += a cada repetição.",
                    ],
                },
                {
                    "titulo": "História e contexto",
                    "paragrafos": [
                        "A lista cargas tem [10, 20, 30]. Precisamos somar todos esses aportes para saber o total.",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "exemplo": "valores = [5, 15]\nsoma = 0\nfor v in valores:\n    soma += v\nprint(soma)",
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Acumule os elementos de cargas em uma variável e imprima o total com print().",
                    ],
                },
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Soma acumulada com sucesso! Energia atual: {energia}.",
            "dicas": [
                "Comece com total = 0 fora do laço for.",
                "Dentro do for, faça total += item; depois do for, faça print(total).",
            ],
        },
        {
            "titulo": "Acompanhar passos do acumulador",
            "objetivo": "Dentro de um laço for sobre cargas, exiba valores ou totais com print().",
            "secoes": [
                {
                    "titulo": "O que você vai aprender",
                    "paragrafos": [
                        "Colocar print() dentro do laço for ajuda a enxergar como o valor muda a cada passo.",
                    ],
                },
                {
                    "titulo": "História e contexto",
                    "paragrafos": [
                        "O técnico quer acompanhar cada leitura da lista cargas durante a varredura.",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "exemplo": "nums = [2, 4, 6]\nfor n in nums:\n    print(n * 2)",
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Percorra cargas com for e chame print() dentro do laço para mostrar os passos.",
                    ],
                },
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Varredura passo a passo concluída! Energia atual: {energia}.",
            "dicas": [
                "Indente o print() dentro do bloco for.",
                "Cada repetição de cargas vai gerar uma linha na tela.",
            ],
        },
    ],
}