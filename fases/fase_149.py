# -*- coding: utf-8 -*-
"""Fase 149 — Cidade 03 | Conceito: atualizar contador e acumulador no mesmo laço for."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_for = any(isinstance(no, ast.For) for no in ast.walk(arvore))
    cont = env.get("passos_contados")
    soma = env.get("soma_passos")
    if (
        tem_for
        and isinstance(cont, int)
        and not isinstance(cont, bool)
        and cont >= 3
        and isinstance(soma, (int, float))
        and not isinstance(soma, bool)
        and soma >= 12
    ):
        return None
    if not tem_for:
        return "Use um laço for para atualizar passos_contados e soma_passos."
    return "Deixe passos_contados >= 3 e soma_passos >= 12."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 149,
    "titulo": "Contador e Acumulador Juntos",
    "conceito_logica": "Manter contador e acumulador simultâneos dentro de for",
    "boas_vindas_aria": "Na Fase 149 você atualiza um contador e um acumulador juntos dentro do mesmo laço for.",
    "missoes": [
        {
            "titulo": "Atualizar passos_contados (>= 3) e soma_passos (>= 12)",
            "objetivo": "Use for para deixar passos_contados >= 3 e soma_passos >= 12.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Duas métricas no mesmo laço",
                    "paragrafos": [
                        "Em um único laço for, você pode atualizar mais de uma variável — por exemplo, quantos passos ocorreram e qual a soma acumulada.",
                        "Isso evita percorrer a mesma faixa duas vezes.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Inicie passos_contados = 0 e soma_passos = 0, use for e atualize ambos.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Laço", "Use for."],
                ["Métricas", "passos_contados >= 3 e soma_passos >= 12."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Contador e acumulador atualizados! Energia atual: {energia}.",
            "dicas": [
                "Comece com passos_contados = 0 e soma_passos = 0.",
                "Use for v in range(3, 7): e dentro faça passos_contados += 1 e soma_passos += v.",
                "4 passos e soma 3 + 4 + 5 + 6 = 18.",
            ],
        }
    ],
}