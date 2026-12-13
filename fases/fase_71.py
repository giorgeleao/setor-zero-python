# -*- coding: utf-8 -*-
"""Fase 71 — Cidade 02: Malha Conectada | Conceito: if/else encadeado por faixas."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    ifs = [no for no in ast.walk(arvore) if isinstance(no, ast.If)]
    tem_encadeado = len(ifs) >= 2 or any(
        any(isinstance(sub, ast.If) for sub in ast.walk(no) if sub is not no)
        for no in ifs
    )
    prioridade = env.get("prioridade")
    if tem_encadeado and isinstance(prioridade, str) and len(prioridade.strip()) > 0:
        return None
    if not tem_encadeado:
        return "Use mais de um bloco if (ou um if dentro de outro if/else) para tratar diferentes faixas."
    return "Defina a variável prioridade com um texto ao final da decisão."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 71,
    "titulo": "Faixas de Prioridade Encadeadas",
    "conceito_logica": "Decisões encadeadas com if / else",
    "boas_vindas_aria": "Na Fase 71 você encadeia decisões para classificar sinais em mais de dois cenários na malha.",
    "missoes": [
        {
            "titulo": "Classificar prioridade em faixas",
            "objetivo": "Use decisões encadeadas (mais de um if) e defina prioridade como texto.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Decisões encadeadas",
                    "paragrafos": [
                        "Quando há três ou mais situações (baixa, média, alta), uma única comparação pode não bastar.",
                        "Encadear blocos if e else permite refinar a resposta conforme o valor analisado.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Crie uma variável numérica, use pelo menos dois blocos if e atribua um texto a prioridade.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Decisão", "Utilize pelo menos 2 blocos if."],
                ["Variável", "prioridade deve ser uma string não vazia."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Prioridade classificada por faixas! Energia atual: {energia}.",
            "dicas": [
                "Defina uma variável como carga = 75.",
                "Use um if para valores altos e outro if (ou else com if interno) para valores médios/baixos.",
                'Atribua um texto a prioridade, como prioridade = "alta".',
            ],
        }
    ],
}