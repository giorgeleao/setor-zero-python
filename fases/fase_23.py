# -*- coding: utf-8 -*-
"""Fase 23 — Divisão inteira (//) e resto da divisão (%)."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "celulas": 17, "por_caixa": 5}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Calcule a divisão inteira com // e exiba o resultado com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "numero": 14}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Use o operador % (resto da divisão) para testar numero e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 23,
    "titulo": "Distribuição em Lotes",
    "conceito_logica": "Usar divisão inteira (//) e resto da divisão (%)",
    "boas_vindas_aria": "Fase 23: // dá o quociente inteiro e % dá o que sobra na divisão.",
    "missoes": [
        {
            "titulo": "Calcular lotes inteiros com //",
            "objetivo": "Use celulas // por_caixa para calcular quantos lotes completos cabem e exiba com print().",
            "secoes": [
                {
                    "titulo": "O que você vai aprender",
                    "paragrafos": [
                        "O operador // faz a divisão inteira, descartando a parte decimal e retornando apenas quantas vezes inteiras o divisor cabe.",
                    ],
                },
                {
                    "titulo": "História e contexto",
                    "paragrafos": [
                        "Temos celulas = 17 e cada caixa comporta por_caixa = 5 unidades. Quantas caixas cheias conseguimos montar?",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "exemplo": "itens = 11\ncapacidade = 4\nprint(itens // capacidade)",
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Calcule celulas // por_caixa e imprima o resultado com print().",
                    ],
                },
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Lotes inteiros calculados! Energia atual: {energia}.",
            "dicas": [
                "Use duas barras // entre celulas e por_caixa.",
                "Chame print(celulas // por_caixa).",
            ],
        },
        {
            "titulo": "Verificar par ou ímpar com %",
            "objetivo": "Use numero % 2 == 0 dentro de if / else e exiba se o número é par ou ímpar com print().",
            "secoes": [
                {
                    "titulo": "O que você vai aprender",
                    "paragrafos": [
                        "O operador % (módulo) retorna o resto da divisão. Quando numero % 2 == 0, o número é par.",
                    ],
                },
                {
                    "titulo": "História e contexto",
                    "paragrafos": [
                        "O barramento alterna canais pares e ímpares. Avalie a variável numero = 14.",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "exemplo": 'n = 9\nif n % 2 == 0:\n    print("Par")\nelse:\n    print("Impar")',
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Use numero % 2 == 0 em um if / else e mostre o resultado com print().",
                    ],
                },
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Paridade verificada com %! Energia atual: {energia}.",
            "dicas": [
                "Use % para pegar o resto da divisão por 2.",
                "Compare o resto com == 0 dentro do if.",
            ],
        },
    ],
}