# -*- coding: utf-8 -*-
"""Fase 184 — Cidade 06 | Conceito: guardar expressão com and em variável booleana."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_assign_and = any(
        isinstance(no, ast.Assign)
        and any(isinstance(t, ast.Name) and t.id == "conexao_firmada" for t in no.targets)
        and isinstance(no.value, ast.BoolOp)
        and isinstance(no.value.op, ast.And)
        for no in ast.walk(arvore)
    )
    val = env.get("conexao_firmada")
    if tem_assign_and and isinstance(val, bool) and val is True:
        return None
    if not tem_assign_and:
        return "Atribua diretamente uma expressão com and à variável conexao_firmada."
    return "A expressão com and deve resultar em True para conexao_firmada."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 184,
    "titulo": "Expressão com and em Variável",
    "conceito_logica": "Armazenar resultado lógico de and diretamente em variável",
    "boas_vindas_aria": "Na Fase 184 você guarda o resultado de uma expressão com and direto em conexao_firmada.",
    "missoes": [
        {
            "titulo": "Definir conexao_firmada = True com and",
            "objetivo": "Faça conexao_firmada receber uma expressão com and que avalie como True.",
            "secoes": [
                {
                    "titulo": "Novo conceito: and direto na atribuição",
                    "paragrafos": [
                        "Guardar o resultado de um and em variável deixa a condição nomeada e fácil de ler depois.",
                        "Só avalia True quando todas as partes forem verdadeiras.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Defina variáveis e faça conexao_firmada receber uma expressão com and avaliando True.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Atribuição", "conexao_firmada deve receber expressão com and."],
                ["Resultado", "conexao_firmada deve ser True."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Conexão firmada com and! Energia atual: {energia}.",
            "dicas": [
                "Crie sinal_ok = True e latencia_baixa = True.",
                "Escreva conexao_firmada = sinal_ok and latencia_baixa.",
                "True and True resulta em True.",
            ],
        }
    ],
}