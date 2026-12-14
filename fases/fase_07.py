# -*- coding: utf-8 -*-
"""Fase 07 — Tomar decisões com if e else."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "nivel_agua": 75}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Escreva uma estrutura if / else avaliando nivel_agua e exiba uma mensagem com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "nivel_agua": 25}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Use if / else com nivel_agua e mostre o resultado com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 7,
    "titulo": "Comporta Inteligente",
    "conceito_logica": "Decidir caminhos no código com if e else",
    "boas_vindas_aria": "Fase 7: vamos ensinar o código a escolher caminhos com if e else.",
    "missoes": [
        {
            "titulo": "Decidir com nível alto",
            "objetivo": "Use if nivel_agua > 50: e else: para exibir uma mensagem com print().",
            "secoes": [
                {
                    "titulo": "O que você vai aprender",
                    "paragrafos": [
                        "Você aprende a usar if (se) e else (senão) para executar um bloco quando a condição é verdadeira e outro quando é falsa.",
                    ],
                },
                {
                    "titulo": "História e contexto",
                    "paragrafos": [
                        "O reservatório está com nivel_agua = 75. O sistema precisa decidir a ação da comporta.",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "exemplo": 'pressao = 80\nif pressao > 50:\n    print("Valvula aberta")\nelse:\n    print("Valvula fechada")',
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Escreva if nivel_agua > 50: com print(...) e else: com print(...).",
                    ],
                },
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Decisão da comporta executada! Energia atual: {energia}.",
            "dicas": [
                "Use dois-pontos (:) no final de if ...: e else:.",
                "Recue o print() dentro de cada bloco.",
            ],
        },
        {
            "titulo": "Testar comportamento no else",
            "objetivo": "Escreva um bloco if / else com nivel_agua (agora 25) e exiba com print().",
            "secoes": [
                {
                    "titulo": "O que você vai aprender",
                    "paragrafos": [
                        "Quando a condição do if não é atendida, o Python entra automaticamente no bloco else.",
                    ],
                },
                {
                    "titulo": "História e contexto",
                    "paragrafos": [
                        "Agora a leitura caiu para nivel_agua = 25. Veja como o mesmo código responde a outro valor.",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "exemplo": 'pressao = 20\nif pressao > 50:\n    print("Valvula aberta")\nelse:\n    print("Valvula fechada")',
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Escreva if / else comparando nivel_agua e mostre o status com print().",
                    ],
                },
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Caminho alternativo testado! Energia atual: {energia}.",
            "dicas": [
                "A estrutura if / else funciona para qualquer valor de nivel_agua.",
                "Confira a indentação das linhas dentro de if e else.",
            ],
        },
    ],
}