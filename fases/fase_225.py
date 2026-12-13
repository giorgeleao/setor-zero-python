# -*- coding: utf-8 -*-
"""Fase 225 — Cidade 05 | Conceito: comparação encadeada de intervalo dentro de if."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_if_encadeado = any(
        isinstance(no, ast.If)
        and isinstance(no.test, ast.Compare)
        and len(no.test.ops) >= 2
        for no in ast.walk(arvore)
    )
    ok = env.get("intervalo_valido5")
    if tem_if_encadeado and isinstance(ok, bool) and ok is True:
        return None
    if not tem_if_encadeado:
        return "Use uma comparação encadeada no if (ex.: if 10 <= pulso <= 30:)."
    return "A variável intervalo_valido5 deve ser True."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 225,
    "titulo": "Comparação Encadeada no if",
    "conceito_logica": "Expressão comparativa encadeada (a <= x <= b) em condicional if",
    "boas_vindas_aria": "Na Fase 225 você usa uma comparação encadeada no if para checar se um valor está entre dois limites.",
    "missoes": [
        {
            "titulo": "Validar intervalo_valido5 = True com comparação encadeada",
            "objetivo": "Use comparação encadeada no if e deixe intervalo_valido5 = True.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Comparação encadeada",
                    "paragrafos": [
                        "Em Python você pode escrever 10 <= x <= 30 diretamente em uma única expressão comparativa.",
                        "Ela confere se x está ao mesmo tempo acima ou igual a 10 e abaixo ou igual a 30.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Defina uma variável dentro do intervalo, use comparação encadeada no if e deixe intervalo_valido5 = True.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Condição", "if deve ter comparação encadeada (2 ou mais operadores)."],
                ["Resultado", "intervalo_valido5 deve ser True."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Intervalo encadeado validado! Energia atual: {energia}.",
            "dicas": [
                "Crie pulso = 20.",
                "Use if 10 <= pulso <= 30: intervalo_valido5 = True.",
                "20 está entre 10 e 30.",
            ],
        }
    ],
}