# -*- coding: utf-8 -*-
"""Fase 114 — Cidade 03: Núcleo Violeta | Conceito: amplitude numérica entre maior e menor."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_sub = any(isinstance(no, ast.BinOp) and isinstance(no.op, ast.Sub) for no in ast.walk(arvore))
    amp = env.get("amplitude")
    if tem_sub and isinstance(amp, (int, float)) and not isinstance(amp, bool) and amp >= 10:
        return None
    if not tem_sub:
        return "Use subtração (-) para calcular amplitude entre valor maior e menor."
    return "A variável amplitude deve existir e valer >= 10."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 114,
    "titulo": "Amplitude do Sinal",
    "conceito_logica": "Cálculo de amplitude (diferença entre máximo e mínimo)",
    "boas_vindas_aria": "Na Fase 114 você calcula a amplitude de um sinal subtraindo o valor mínimo do valor máximo.",
    "missoes": [
        {
            "titulo": "Calcular amplitude >= 10",
            "objetivo": "Defina valores máximo e mínimo e calcule amplitude >= 10 usando -.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Amplitude",
                    "paragrafos": [
                        "A amplitude mede a distância total entre o ponto mais alto e o ponto mais baixo de uma série.",
                        "É calculada fazendo maior - menor.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Crie variáveis de máximo e mínimo e calcule amplitude = maximo - minimo com valor >= 10.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Operação", "Use subtração (-)."],
                ["Resultado", "amplitude >= 10."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Amplitude calculada com sucesso! Energia atual: {energia}.",
            "dicas": [
                "Defina maximo = 45 e minimo = 15.",
                "Calcule amplitude = maximo - minimo.",
                "45 - 15 resulta em 30 (>= 10).",
            ],
        }
    ],
}