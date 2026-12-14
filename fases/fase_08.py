# -*- coding: utf-8 -*-
"""Fase 08 — Tratar múltiplos cenários com if, elif e else."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "carga_pct": 85}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Use if, elif e else com carga_pct e exiba o resultado com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "carga_pct": 20}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Escreva if, elif e else para carga_pct e mostre a mensagem com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 8,
    "titulo": "Modos de Operação",
    "conceito_logica": "Criar várias faixas de decisão com if, elif e else",
    "boas_vindas_aria": "Fase 8: vamos organizar três faixas de decisão usando if, elif e else.",
    "missoes": [
        {
            "titulo": "Classificar carga alta e média",
            "objetivo": "Use if, elif e else com carga_pct e exiba a faixa com print().",
            "secoes": [
                {
                    "titulo": "O que você vai aprender",
                    "paragrafos": [
                        "Você aprende a usar elif ('senão, se') para criar mais de duas condições em sequência.",
                    ],
                },
                {
                    "titulo": "História e contexto",
                    "paragrafos": [
                        "A rede informa carga_pct = 85. O painel classifica se a carga está alta, média ou baixa.",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "exemplo": 'valor = 60\nif valor >= 70:\n    print("Alto")\nelif valor >= 30:\n    print("Medio")\nelse:\n    print("Baixo")',
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Escreva uma estrutura com if, elif e else usando carga_pct e print().",
                    ],
                },
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Faixa de carga classificada! Energia atual: {energia}.",
            "dicas": [
                "Use if ...:, depois elif ...: e por fim else:.",
                "Lembre-se de indar os comandos print() dentro de cada bloco.",
            ],
        },
        {
            "titulo": "Classificar carga baixa com else",
            "objetivo": "Use if, elif e else com carga_pct (agora 20) e exiba o resultado com print().",
            "secoes": [
                {
                    "titulo": "O que você vai aprender",
                    "paragrafos": [
                        "Quando nenhuma das condições anteriores (if ou elif) é verdadeira, o else assume o caso restante.",
                    ],
                },
                {
                    "titulo": "História e contexto",
                    "paragrafos": [
                        "Agora carga_pct está em 20. Valide a classificação com if, elif e else.",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "exemplo": 'valor = 15\nif valor >= 70:\n    print("Alto")\nelif valor >= 30:\n    print("Medio")\nelse:\n    print("Baixo")',
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Escreva if, elif e else com carga_pct e exiba uma mensagem com print().",
                    ],
                },
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Modo de operação validado! Energia atual: {energia}.",
            "dicas": [
                "Confira se há dois-pontos (:) no final de if, elif e else.",
                "Use print() dentro de cada ramo.",
            ],
        },
    ],
}