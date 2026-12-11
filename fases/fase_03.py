# -*- coding: utf-8 -*-
"""Fase 03: Ponte Entre Dois Painéis — cálculos e operadores aritméticos."""
import ast


def _ini_3_1(ctx):
    return {"energia_base": ctx["energia"], "painel_a": 20, "painel_b": 30}


def _ver_3_1(arvore, saida, env, ini):
    tem_binop = any(isinstance(no, ast.BinOp) for no in ast.walk(arvore))
    if not tem_binop:
        return "Use um operador como + para somar painel_a e painel_b."
    if "total" not in env or not isinstance(env["total"], (int, float)) or isinstance(env["total"], bool):
        return "Guarde o resultado em uma variável chamada total."
    esperado = ini["painel_a"] + ini["painel_b"]
    if env["total"] != esperado:
        return f"A soma de painel_a ({ini['painel_a']}) e painel_b ({ini['painel_b']}) deve ser {esperado}."
    if str(esperado) not in saida:
        return "Exiba o resultado usando print(total)."
    return None


def _eng_3_1(env, ini, saida):
    return ini["energia_base"] + int(env["total"])


def _ini_3_2(ctx):
    return {"energia_base": ctx["energia"], "painel_a": 20, "painel_b": 30, "perda": 10}


def _ver_3_2(arvore, saida, env, ini):
    binops = [no for no in ast.walk(arvore) if isinstance(no, ast.BinOp)]
    if not binops:
        return "Faça uma conta combinando as variáveis disponíveis."
    if "liquido" not in env or not isinstance(env["liquido"], (int, float)) or isinstance(env["liquido"], bool):
        return "Guarde o valor final em uma variável chamada liquido."
    esperado = ini["painel_a"] + ini["painel_b"] - ini["perda"]
    if env["liquido"] != esperado:
        return f"Considere painel_a ({ini['painel_a']}), painel_b ({ini['painel_b']}) e perda ({ini['perda']}): esperado {esperado}."
    if str(esperado) not in saida:
        return "Mostre o resultado com print(liquido)."
    return None


def _eng_3_2(env, ini, saida):
    return ini["energia_base"] + int(env["liquido"])


FASE = {
    "numero": 3,
    "titulo": "Ponte Entre Dois Painéis",
    "boas_vindas_aria": "Dois geradores vizinhos voltaram a girar, mas cada um sozinho tem pouca força. Precisamos calcular a energia combinada.",
    "missoes": [
        {
            "titulo": "Somar os Dois Geradores",
            "objetivo": "Calcule total = painel_a + painel_b e exiba com print(total).",
            "secoes": [
                {
                    "titulo": "História",
                    "paragrafos": [
                        "O painel_a (20) e o painel_b (30) estão ativos em lados opostos da via. Juntos, eles podem alimentar os primeiros postes da avenida.",
                    ],
                },
                {
                    "titulo": "O que vamos aprender",
                    "paragrafos": [
                        "O Python pode fazer contas diretamente com números e variáveis usando operadores como + (soma), - (subtração), * (multiplicação) e / (divisão).",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "paragrafos": [
                        "Veja como calcular o total de páginas lidas em dois dias:",
                    ],
                    "exemplo": "ontem = 12\nhoje = 18\ntotal_lido = ontem + hoje\nprint(total_lido)",
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Some painel_a e painel_b em total e mostre o valor com print(total).",
                    ],
                },
            ],
            "inicial": _ini_3_1,
            "verificar": _ver_3_1,
            "energia_final": _eng_3_1,
            "sucesso": "Os dois painéis agora somam forças na rede! Energia: {energia}.",
            "dicas": [
                "Use os nomes exatos painel_a e painel_b.",
                "Guarde a soma em total: total = painel_a + painel_b.",
                "Finalize com print(total).",
            ],
        },
        {
            "titulo": "Descontar a Perda do Cabo",
            "objetivo": "Calcule liquido = painel_a + painel_b - perda e exiba com print(liquido).",
            "secoes": [
                {
                    "titulo": "História",
                    "paragrafos": [
                        "A soma dos geradores é boa, mas um cabo antigo apresenta perda de 10 unidades no trajeto. Precisamos saber o que chega de fato.",
                    ],
                },
                {
                    "titulo": "O que vamos aprender",
                    "paragrafos": [
                        "Podemos encadear mais de uma operação na mesma expressão, como somar e depois subtrair.",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "paragrafos": [
                        "Exemplo com orçamento e gasto de um lanche:",
                    ],
                    "exemplo": "carteira = 50\nlanche = 15\nsobra = carteira - lanche\nprint(sobra)",
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Calcule liquido usando painel_a, painel_b e perda, e exiba com print(liquido).",
                    ],
                },
            ],
            "inicial": _ini_3_2,
            "verificar": _ver_3_2,
            "energia_final": _eng_3_2,
            "sucesso": "Energia líquida calculada com precisão! Energia: {energia}.",
            "dicas": [
                "As variáveis disponíveis são painel_a, painel_b e perda.",
                "Subtraia perda após somar os dois painéis.",
                "Mostre o resultado com print(liquido).",
            ],
        },
    ],
}