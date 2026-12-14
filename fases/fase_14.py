# -*- coding: utf-8 -*-
"""Fase 14 — Comparar valores com ==, !=, >= e <=."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "codigo_acesso": 101}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Faça uma comparação com == ou != dentro de if e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "pressao": 12}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Compare pressao usando >= ou <= dentro de if e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 14,
    "titulo": "Calibração de Sensores",
    "conceito_logica": "Comparar valores com ==, !=, >= e <=",
    "boas_vindas_aria": "Fase 14: vamos comparar leituras de sensores usando operadores relacionais.",
    "missoes": [
        {
            "titulo": "Verificar igualdade com ==",
            "objetivo": "Use if codigo_acesso == 101: (ou !=) e exiba uma mensagem com print().",
            "secoes": [
                {
                    "titulo": "O que você vai aprender",
                    "paragrafos": [
                        "Para testar se dois valores são iguais, usamos == (dois sinais de igual). Um único = serve para guardar valor em variável.",
                    ],
                },
                {
                    "titulo": "História e contexto",
                    "paragrafos": [
                        "O terminal recebeu codigo_acesso = 101 e precisa validar o código.",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "exemplo": 'canal = 5\nif canal == 5:\n    print("Canal sintonizado")',
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Escreva um if comparando codigo_acesso com == (ou !=) e mostre com print().",
                    ],
                },
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Código conferido! Energia atual: {energia}.",
            "dicas": [
                "Lembre-se: igualdade usa == (dois iguais).",
                "Coloque : no fim da linha do if e indente o print().",
            ],
        },
        {
            "titulo": "Checar limites com >= ou <=",
            "objetivo": "Use if pressao >= 10: (ou <=) e exiba uma mensagem com print().",
            "secoes": [
                {
                    "titulo": "O que você vai aprender",
                    "paragrafos": [
                        "Os operadores >= ('maior ou igual a') e <= ('menor ou igual a') incluem o valor exato do limite.",
                    ],
                },
                {
                    "titulo": "História e contexto",
                    "paragrafos": [
                        "A tubulação marca pressao = 12. Vamos verificar se está dentro do limite mínimo de 10.",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "exemplo": 'velocidade = 60\nif velocidade <= 60:\n    print("Dentro do limite")',
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Compare pressao com >= ou <= dentro de um if e exiba com print().",
                    ],
                },
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Limite de pressão avaliado! Energia atual: {energia}.",
            "dicas": [
                "Use >= ou <= sem espaço entre os dois símbolos.",
                "Mostre o resultado usando print().",
            ],
        },
    ],
}