# -*- coding: utf-8 -*-
"""Fase 108 — Cidade 03: Núcleo Violeta | Conceito: acumular em laço apenas quando dois critérios passam."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_for = any(isinstance(no, ast.For) for no in ast.walk(arvore))
    tem_if_and = any(
        isinstance(no, ast.If)
        and isinstance(no.test, ast.BoolOp)
        and isinstance(no.test.op, ast.And)
        for no in ast.walk(arvore)
    )
    total = env.get("carga_filtrada")
    if tem_for and tem_if_and and isinstance(total, (int, float)) and not isinstance(total, bool) and total >= 10:
        return None
    if not (tem_for and tem_if_and):
        return "Combine um laço for com um if que use and para filtrar e acumular carga_filtrada."
    return "Faça carga_filtrada chegar a pelo menos 10."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 108,
    "titulo": "Filtro Duplo em Laço for",
    "conceito_logica": "Acumulação condicionada a regra dupla (for + if + and)",
    "boas_vindas_aria": "Na Fase 108 o laço for só acumula em carga_filtrada quando duas condições passam juntas no if.",
    "missoes": [
        {
            "titulo": "Acumular carga_filtrada com for, if e and",
            "objetivo": "Use for e if com and para acumular carga_filtrada >= 10.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Filtro composto em laço",
                    "paragrafos": [
                        "Ao percorrer uma sequência com for, usar and dentro do if permite exigir mais de um critério por item.",
                        "Apenas os itens aprovados entram na soma final.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Inicie carga_filtrada = 0, use for e if ... and ...: e termine com carga_filtrada >= 10.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Estruturas", "Use for e um if com and."],
                ["Meta", "carga_filtrada >= 10."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Filtro duplo em laço concluído! Energia atual: {energia}.",
            "dicas": [
                "Comece com carga_filtrada = 0.",
                "Use for i in range(1, 8): e if i >= 2 and i % 2 == 0:.",
                "Dentro do if, faça carga_filtrada += i (2 + 4 + 6 = 12).",
            ],
        }
    ],
}