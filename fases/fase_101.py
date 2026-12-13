# -*- coding: utf-8 -*-
"""Fase 101 — Cidade 03: Núcleo Violeta | Conceito: variáveis de estado e leitura inicial."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_assign = any(
        isinstance(no, ast.Assign)
        and any(isinstance(t, ast.Name) and t.id == "pulso_violeta" for t in no.targets)
        for no in ast.walk(arvore)
    )
    val = env.get("pulso_violeta")
    if tem_assign and isinstance(val, int) and not isinstance(val, bool) and val >= 15:
        return None
    if not tem_assign:
        return "Crie a variável pulso_violeta e atribua um número inteiro a ela."
    return "A variável pulso_violeta deve ser um número inteiro >= 15."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 101,
    "titulo": "Pulso do Núcleo Violeta",
    "conceito_logica": "Variáveis de estado e leitura inicial em novo setor",
    "boas_vindas_aria": "Bem-vindo à Cidade 03 — Núcleo Violeta! Na Fase 101 você inicia a leitura da rede com pulso_violeta.",
    "missoes": [
        {
            "titulo": "Registrar pulso_violeta >= 15",
            "objetivo": "Defina pulso_violeta como número inteiro >= 15.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Estado inicial do setor",
                    "paragrafos": [
                        "Ao entrar em um novo setor, organizamos os dados principais em variáveis com nomes claros.",
                        "Um bom nome facilita ler o programa depois sem precisar adivinhar o que o número significa.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Crie a variável pulso_violeta com valor inteiro maior ou igual a 15.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Variável", "Atribua um inteiro a pulso_violeta."],
                ["Meta", "pulso_violeta >= 15."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Núcleo Violeta inicializado! Energia atual: {energia}.",
            "dicas": [
                "Use pulso_violeta = 20.",
                "Não coloque aspas em volta do número para manter como inteiro.",
                "Confira se o nome está escrito exatamente como pulso_violeta.",
            ],
        }
    ],
}