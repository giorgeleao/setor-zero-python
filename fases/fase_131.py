# -*- coding: utf-8 -*-
"""Fase 131 — Cidade 04 | Conceito: variáveis iniciais e atribuição em novo setor."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_assign = any(
        isinstance(no, ast.Assign)
        and any(isinstance(t, ast.Name) and t.id == "pulso_setor4" for t in no.targets)
        for no in ast.walk(arvore)
    )
    val = env.get("pulso_setor4")
    if tem_assign and isinstance(val, int) and not isinstance(val, bool) and val >= 20:
        return None
    if not tem_assign:
        return "Crie a variável pulso_setor4 e atribua um número inteiro a ela."
    return "A variável pulso_setor4 deve ser inteira e >= 20."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 131,
    "titulo": "Pulso Inicial da Cidade 04",
    "conceito_logica": "Variáveis e atribuição de estado inicial em nova etapa",
    "boas_vindas_aria": "Bem-vindo à Cidade 04! Na Fase 131 você registra pulso_setor4 para inaugurar a nova etapa.",
    "missoes": [
        {
            "titulo": "Registrar pulso_setor4 >= 20",
            "objetivo": "Defina pulso_setor4 como número inteiro >= 20.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Estado inicial da etapa",
                    "paragrafos": [
                        "Cada nova etapa começa definindo variáveis claras que representam os parâmetros principais do sistema.",
                        "Nomes descritivos evitam confusão conforme a lógica fica mais rica.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Crie pulso_setor4 com um valor inteiro maior ou igual a 20.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Variável", "Atribua um inteiro a pulso_setor4."],
                ["Meta", "pulso_setor4 >= 20."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Cidade 04 iniciada! Energia atual: {energia}.",
            "dicas": [
                "Use pulso_setor4 = 25.",
                "Mantenha como número inteiro (sem aspas).",
                "Verifique o nome exato: pulso_setor4.",
            ],
        }
    ],
}