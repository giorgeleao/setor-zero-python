# -*- coding: utf-8 -*-
"""Fase 09 — Repetir instruções com laço for e range()."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0)}


def _ver_m1(arvore, saida, env, ini):
    linhas = [ln for ln in saida.splitlines() if ln.strip()]
    if len(linhas) < 2:
        return "Use um laço for com range(...) para exibir várias linhas com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "pulsos": 4}


def _ver_m2(arvore, saida, env, ini):
    linhas = [ln for ln in saida.splitlines() if ln.strip()]
    if len(linhas) < 3:
        return "Use for com range(pulsos) ou outro número para gerar pelo menos 3 linhas com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 9,
    "titulo": "Pulso Sequencial",
    "conceito_logica": "Repetir ações com for e range()",
    "boas_vindas_aria": "Fase 9: vamos automatizar repetições com for e range().",
    "missoes": [
        {
            "titulo": "Gerar sequência com range()",
            "objetivo": "Use for com range(...) e chame print() dentro do bloco.",
            "secoes": [
                {
                    "titulo": "O que você vai aprender",
                    "paragrafos": [
                        "Você aprende a repetir um bloco de código usando for e range(n), evitando copiar e colar comandos.",
                    ],
                },
                {
                    "titulo": "História e contexto",
                    "paragrafos": [
                        "Os postes do setor precisam de um pulso repetido para sincronizar o sinal.",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "exemplo": "for passo in range(3):\n    print(passo)",
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Crie um laço for com range(...) e imprima algo dentro dele com print().",
                    ],
                },
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Sequência inicial enviada! Energia atual: {energia}.",
            "dicas": [
                "Escreva for i in range(3): e recuere o print() na linha seguinte.",
                "O print() precisa estar indentado dentro do for.",
            ],
        },
        {
            "titulo": "Repetir usando a variável pulsos",
            "objetivo": "Use for com range(pulsos) (ou range(4)) e exiba cada passo com print().",
            "secoes": [
                {
                    "titulo": "O que você vai aprender",
                    "paragrafos": [
                        "Você também pode passar uma variável inteira dentro de range(), como range(pulsos).",
                    ],
                },
                {
                    "titulo": "História e contexto",
                    "paragrafos": [
                        "O controlador definiu pulsos = 4 para a próxima rodada de sincronização.",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "exemplo": "vezes = 3\nfor k in range(vezes):\n    print(k)",
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Use for com range(pulsos) e mostre uma saída com print() dentro do laço.",
                    ],
                },
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Sincronização concluída! Energia atual: {energia}.",
            "dicas": [
                "A variável pulsos já existe no ambiente valendo 4.",
                "Use for i in range(pulsos): e indentação no print().",
            ],
        },
    ],
}