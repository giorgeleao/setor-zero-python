# -*- coding: utf-8 -*-
"""Fase 201 — Cidade 05 | Conceito: variáveis iniciais e atribuição na Cidade 05."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_assign = any(
        isinstance(no, ast.Assign)
        and any(isinstance(t, ast.Name) and t.id == "pulso_setor7" for t in no.targets)
        for no in ast.walk(arvore)
    )
    val = env.get("pulso_setor7")
    if tem_assign and isinstance(val, int) and not isinstance(val, bool) and val >= 20:
        return None
    if not tem_assign:
        return "Crie a variável pulso_setor7 e atribua um número inteiro a ela."
    return "A variável pulso_setor7 deve ser inteira e >= 20."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 201,
    "titulo": "Pulso Inicial da Cidade 05",
    "conceito_logica": "Variáveis e atribuição de estado inicial na Cidade 05",
    "boas_vindas_aria": "Bem-vindo à Cidade 05! Na Fase 201 você registra pulso_setor7 para abrir o novo setor.",
    "missoes": [
        {
            "titulo": "Registrar pulso_setor7 >= 20",
            "objetivo": "Defina pulso_setor7 como número inteiro >= 20.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Estado inicial da Cidade 05",
                    "paragrafos": [
                        "Ao iniciar a Cidade 05, definimos pulso_setor7 com um valor inteiro claro para representar o sinal inicial.",
                        "Nomes bem escolhidos tornam o código mais legível em cada etapa.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Crie pulso_setor7 com valor inteiro maior ou igual a 20.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Variável", "Atribua um inteiro a pulso_setor7."],
                ["Meta", "pulso_setor7 >= 20."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Cidade 05 iniciada! Energia atual: {energia}.",
            "dicas": [
                "Use pulso_setor7 = 25.",
                "Mantenha como inteiro (sem aspas).",
                "Confira o nome exato: pulso_setor7.",
            ],
        }
    ],
}