# -*- coding: utf-8 -*-
"""Fase 103 — Cidade 03: Núcleo Violeta | Conceito: guardar resultado de comparação em variável."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_assign_comp = any(
        isinstance(no, ast.Assign)
        and any(isinstance(t, ast.Name) and t.id == "sinal_forte" for t in no.targets)
        and isinstance(no.value, ast.Compare)
        for no in ast.walk(arvore)
    )
    val = env.get("sinal_forte")
    if tem_assign_comp and isinstance(val, bool) and val is True:
        return None
    if not tem_assign_comp:
        return "Atribua diretamente uma comparação (ex.: sinal_forte = nivel > 50) à variável sinal_forte."
    return "A comparação deve resultar em True para sinal_forte."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 103,
    "titulo": "Comparação Direta em Variável",
    "conceito_logica": "Armazenar resultado booleano de comparação em variável",
    "boas_vindas_aria": "Na Fase 103 você guarda o resultado de uma comparação direto dentro de uma variável booleana.",
    "missoes": [
        {
            "titulo": "Definir sinal_forte com comparação",
            "objetivo": "Faça sinal_forte receber uma comparação que avalie como True.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Comparação como valor",
                    "paragrafos": [
                        "Uma comparação como carga >= 50 já produz True ou False.",
                        "Você pode guardar esse resultado direto em uma variável sem precisar escrever um if apenas para atribuir True.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Crie uma variável numérica e faça sinal_forte receber uma comparação verdadeira.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Atribuição", "sinal_forte deve receber uma expressão de comparação."],
                ["Valor", "sinal_forte deve ser True."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Expressão booleana armazenada! Energia atual: {energia}.",
            "dicas": [
                "Defina carga = 80.",
                "Escreva sinal_forte = carga >= 50.",
                "Como 80 >= 50 é verdadeiro, sinal_forte vira True.",
            ],
        }
    ],
}