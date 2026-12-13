# -*- coding: utf-8 -*-
"""Fase 107 — Cidade 03: Núcleo Violeta | Conceito: calcular variação/diferença entre duas etapas."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_sub = any(isinstance(no, ast.BinOp) and isinstance(no.op, ast.Sub) for no in ast.walk(arvore))
    variacao = env.get("variacao_violeta")
    if tem_sub and isinstance(variacao, (int, float)) and not isinstance(variacao, bool) and variacao >= 10:
        return None
    if not tem_sub:
        return "Use subtração (-) para calcular variacao_violeta entre leitura nova e leitura anterior."
    return "A variável variacao_violeta deve existir e ser >= 10."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 107,
    "titulo": "Variação Entre Leituras",
    "conceito_logica": "Medição de variação entre estado atual e estado anterior",
    "boas_vindas_aria": "Na Fase 107 você mede quanto o sinal variou entre uma leitura anterior e a leitura atual.",
    "missoes": [
        {
            "titulo": "Calcular variacao_violeta >= 10",
            "objetivo": "Use subtração (-) para calcular variacao_violeta >= 10.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Variação de grandeza",
                    "paragrafos": [
                        "Comparar o valor atual com o valor anterior mostra se a rede subiu ou caiu e de quanto foi a mudança.",
                        "Subtraindo um do outro obtemos a variação numérica direta.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Defina duas leituras e calcule variacao_violeta com subtração resultando em >= 10.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Operação", "Use subtração (-)."],
                ["Resultado", "variacao_violeta >= 10."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Variação calculada no Núcleo Violeta! Energia atual: {energia}.",
            "dicas": [
                "Crie anterior = 20 e atual = 35.",
                "Calcule variacao_violeta = atual - anterior.",
                "35 - 20 resulta em 15 (>= 10).",
            ],
        }
    ],
}