# -*- coding: utf-8 -*-
"""Fase 86 — Cidade 02: Malha Conectada | Conceito: contar ocorrências dentro de um laço while."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_while = any(isinstance(no, ast.While) for no in ast.walk(arvore))
    contagem = env.get("pulsos_contados")
    if tem_while and isinstance(contagem, int) and not isinstance(contagem, bool) and contagem >= 3:
        return None
    if not tem_while:
        return "Use um laço while para contar pulsos_contados."
    return "A variável pulsos_contados deve ser um número inteiro >= 3."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 86,
    "titulo": "Contagem em Laço while",
    "conceito_logica": "Contador incremental dentro de repetição while",
    "boas_vindas_aria": "Na Fase 86 você mantém um contador rodando dentro de um laço while até atingir o alvo.",
    "missoes": [
        {
            "titulo": "Contar pulsos_contados com while",
            "objetivo": "Use while e faça pulsos_contados chegar a pelo menos 3.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Controle em while",
                    "paragrafos": [
                        "Dentro de um while, você pode atualizar tanto a variável da condição quanto um contador de eventos.",
                        "Assim você sabe exatamente quantas vezes o ciclo rodou.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Use while para fazer pulsos_contados atingir >= 3.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Laço", "Utilize while."],
                ["Contador", "pulsos_contados deve ser inteiro >= 3."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Contagem com while concluída! Energia atual: {energia}.",
            "dicas": [
                "Inicie pulsos_contados = 0.",
                "Use while pulsos_contados < 4: e dentro escreva pulsos_contados += 1.",
                "Ao terminar, pulsos_contados vale 4 (>= 3).",
            ],
        }
    ],
}