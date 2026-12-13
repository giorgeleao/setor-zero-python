# -*- coding: utf-8 -*-
"""Fase 177 — Cidade 06 | Conceito: subtração entre valores na Cidade 06."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_sub = any(isinstance(no, ast.BinOp) and isinstance(no.op, ast.Sub) for no in ast.walk(arvore))
    dif = env.get("diferenca_setor6")
    if tem_sub and isinstance(dif, (int, float)) and not isinstance(dif, bool) and dif >= 12:
        return None
    if not tem_sub:
        return "Use subtração (-) para calcular diferenca_setor6."
    return "A variável diferenca_setor6 deve ser >= 12."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 177,
    "titulo": "Diferença de Sinais na Cidade 06",
    "conceito_logica": "Subtração numérica para medir diferença entre leituras",
    "boas_vindas_aria": "Na Fase 177 você calcula diferenca_setor6 usando subtração (-) entre duas leituras.",
    "missoes": [
        {
            "titulo": "Calcular diferenca_setor6 >= 12 com -",
            "objetivo": "Use subtração (-) para obter diferenca_setor6 >= 12.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Diferença direta",
                    "paragrafos": [
                        "Subtrair um valor do outro mostra a distância numérica exata entre duas medições.",
                        "Confira se diferenca_setor6 fica maior ou igual a 12.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Defina dois valores e calcule diferenca_setor6 com - resultando em >= 12.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Operação", "Use subtração (-)."],
                ["Resultado", "diferenca_setor6 >= 12."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Diferença na Cidade 06 calculada! Energia atual: {energia}.",
            "dicas": [
                "Crie leitura_alta = 42 e leitura_baixa = 25.",
                "Calcule diferenca_setor6 = leitura_alta - leitura_baixa.",
                "42 - 25 resulta em 17 (>= 12).",
            ],
        }
    ],
}