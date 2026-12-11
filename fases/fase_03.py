# -*- coding: utf-8 -*-
"""Fase 3: Cálculos de Energia — Capítulo 3 da reconstrução."""
import ast


def _tem_operador_binario(arvore, tipo_op):
    return any(
        isinstance(no, ast.BinOp) and isinstance(no.op, tipo_op)
        for no in ast.walk(arvore)
    )


def _eh_numero(val):
    return isinstance(val, (int, float)) and not isinstance(val, bool)


def _verificar_m1(arvore, saida, env, ini):
    for nome in ("gerador_a", "gerador_b", "total"):
        if nome not in env:
            return f"Crie a variável '{nome}' antes de concluir a missão."
    if not (_eh_numero(env["gerador_a"]) and _eh_numero(env["gerador_b"])):
        return "Use valores numéricos em gerador_a e gerador_b."
    if not _tem_operador_binario(arvore, ast.Add):
        return "Use o operador de soma (+) para calcular o total."
    esperado = env["gerador_a"] + env["gerador_b"]
    if env["total"] != esperado:
        return f"A variável 'total' deve ser a soma de gerador_a e gerador_b ({esperado})."
    if saida.strip() != str(esperado):
        return "Exiba o resultado final com print(total)."
    return None


def _verificar_m2(arvore, saida, env, ini):
    for nome in ("energia_bruta", "consumo", "saldo"):
        if nome not in env:
            return f"Crie a variável '{nome}' antes de concluir a missão."
    if not (_eh_numero(env["energia_bruta"]) and _eh_numero(env["consumo"])):
        return "Use valores numéricos em energia_bruta e consumo."
    if not _tem_operador_binario(arvore, ast.Sub):
        return "Use o operador de subtração (-) para calcular o saldo."
    esperado = env["energia_bruta"] - env["consumo"]
    if env["saldo"] != esperado:
        return f"A variável 'saldo' deve ser energia_bruta - consumo ({esperado})."
    if saida.strip() != str(esperado):
        return "Exiba o saldo com print(saldo)."
    return None


FASE = {
    "numero": 3,
    "titulo": "Cálculos de Energia",
    "boas_vindas_aria": (
        "Capítulo 3 — Primeiros Moradores: Com os dois painéis solares ativos, "
        "os primeiros moradores estão voltando para o Setor Zero. Precisamos somar "
        "a força dos geradores e calcular o que sobra após o consumo!"
    ),
    "regras_ast": [
        ["Variáveis numéricas", "Use números sem aspas para realizar contas."],
        ["Operadores + e -", "A missão verifica o uso do operador matemático solicitado."],
        ["Saída com print(...)", "Imprima a variável com o resultado calculado."],
    ],
    "missoes": [
        {
            "titulo": "Soma de Geradores",
            "objetivo": "Defina gerador_a e gerador_b, some em total = gerador_a + gerador_b e exiba total.",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 25,
            "sucesso": (
                "As luzes das janelas se acenderam! O Módulo Residencial 1 voltou a "
                "receber energia estável. Energia atual: {energia}."
            ),
            "dicas": [
                "Atribua números a gerador_a e gerador_b (ex.: 35 e 45).",
                "Calcule total = gerador_a + gerador_b e depois escreva print(total).",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 1: Religando o Bloco Habitacional",
                    "paragrafos": [
                        "O Módulo Residencial 1 precisa que dois geradores auxiliares trabalhem juntos para alimentar todos os andares.",
                        "ARIA acompanha os medidores: 'Some a potência de gerador_a e gerador_b dentro de total para liberar a chave geral.'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": "turbina_1 = 20\nturbina_2 = 30\nsoma = turbina_1 + turbina_2\nprint(soma)",
                },
            ],
        },
        {
            "titulo": "Saldo Após Consumo",
            "objetivo": "Defina energia_bruta e consumo, calcule saldo = energia_bruta - consumo e exiba saldo.",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 30,
            "sucesso": (
                "Cálculo aprovado! As bombas d'água foram ligadas e o Jardim Sul "
                "começou a florescer no meio do concreto. Energia atual: {energia}."
            ),
            "dicas": [
                "Crie energia_bruta e consumo com valores numéricos.",
                "Use saldo = energia_bruta - consumo e exiba com print(saldo).",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 2: Água para o Jardim Sul",
                    "paragrafos": [
                        "Com os apartamentos iluminados, sobrou energia na rede — mas não podemos gastar mais do que geramos, senão o bairro cai de novo.",
                        "ARIA sugere: 'Subtraia o consumo da energia_bruta para descobrir o saldo seguro para irrigar o Jardim Sul.'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": "producao = 90\ngasto = 25\nrestante = producao - gasto\nprint(restante)",
                },
            ],
        },
    ],
}