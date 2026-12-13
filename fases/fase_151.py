# -*- coding: utf-8 -*-
"""Fase 151 — Cidade 04 | Conceito: variáveis iniciais e atribuição na Cidade 04."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_assign = any(
        isinstance(no, ast.Assign)
        and any(isinstance(t, ast.Name) and t.id == "pulso_setor5" for t in no.targets)
        for no in ast.walk(arvore)
    )
    val = env.get("pulso_setor5")
    if tem_assign and isinstance(val, int) and not isinstance(val, bool) and val >= 20:
        return None
    if not tem_assign:
        return "Crie a variável pulso_setor5 e atribua um número inteiro a ela."
    return "A variável pulso_setor5 deve ser inteira e >= 20."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 151,
    "titulo": "Pulso Inicial da Cidade 04",
    "conceito_logica": "Variáveis e atribuição de estado inicial na Cidade 04",
    "boas_vindas_aria": "Bem-vindo à Cidade 04! Na Fase 151 você registra pulso_setor5 para abrir a nova etapa.",
    "missoes": [
        {
            "titulo": "Registrar pulso_setor5 >= 20",
            "objetivo": "Defina pulso_setor5 como número inteiro >= 20.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Estado inicial da Cidade 04",
                    "paragrafos": [
                        "Ao iniciar a Cidade 04, definimos pulso_setor5 com um valor inteiro claro para representar o sinal de entrada.",
                        "Nomes consistentes ajudam a acompanhar o fluxo em etapas maiores.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Crie pulso_setor5 com valor inteiro maior ou igual a 20.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Variável", "Atribua um inteiro a pulso_setor5."],
                ["Meta", "pulso_setor5 >= 20."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Cidade 04 iniciada! Energia atual: {energia}.",
            "dicas": [
                "Use pulso_setor5 = 25.",
                "Mantenha como inteiro (sem aspas).",
                "Confira o nome exato: pulso_setor5.",
            ],
        }
    ],
}