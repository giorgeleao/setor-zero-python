# -*- coding: utf-8 -*-
"""Fase 174 — Cidade 04 | Conceito: guardar comparação com != em variável booleana."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_assign_neq = any(
        isinstance(no, ast.Assign)
        and any(isinstance(t, ast.Name) and t.id == "mudanca_ativa" for t in no.targets)
        and isinstance(no.value, ast.Compare)
        and any(isinstance(op, ast.NotEq) for op in no.value.ops)
        for no in ast.walk(arvore)
    )
    val = env.get("mudanca_ativa")
    if tem_assign_neq and isinstance(val, bool) and val is True:
        return None
    if not tem_assign_neq:
        return "Atribua diretamente uma comparação com != à variável mudanca_ativa."
    return "A comparação com != deve resultar em True para mudanca_ativa."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 174,
    "titulo": "Comparação != em Variável",
    "conceito_logica": "Armazenar resultado booleano de != diretamente em variável",
    "boas_vindas_aria": "Na Fase 174 você guarda o resultado de uma comparação com != direto em mudanca_ativa.",
    "missoes": [
        {
            "titulo": "Definir mudanca_ativa = True com !=",
            "objetivo": "Faça mudanca_ativa receber uma comparação com != que avalie como True.",
            "secoes": [
                {
                    "titulo": "Novo conceito: != direto na atribuição",
                    "paragrafos": [
                        "Escrever mudanca_ativa = atual != anterior já grava True ou False na variável.",
                        "É direto e evita escrever um if só para atribuir True.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Defina dois valores diferentes e faça mudanca_ativa receber a comparação com !=.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Atribuição", "mudanca_ativa deve receber comparação com !=."],
                ["Resultado", "mudanca_ativa deve ser True."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Comparação != armazenada! Energia atual: {energia}.",
            "dicas": [
                "Defina atual = 15 e anterior = 10.",
                "Escreva mudanca_ativa = atual != anterior.",
                "15 != 10 resulta em True.",
            ],
        }
    ],
}