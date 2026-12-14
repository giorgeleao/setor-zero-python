# -*- coding: utf-8 -*-
"""Fase 41 — Escrever decisões curtas com operador ternário."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "bateria": 82}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Use uma expressão condicional (valor_se_verdadeiro if condicao else valor_se_falso) e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "online": False}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Atribua um texto a uma variável usando ternário com online e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 41,
    "titulo": "Decisão Expressa",
    "conceito_logica": "Usar expressão condicional em uma linha (A if cond else B)",
    "boas_vindas_aria": "Fase 41: o operador ternário permite escolher entre dois valores em uma única linha.",
    "missoes": [
        {
            "titulo": "Classificar bateria em uma linha",
            "objetivo": "Use \"OK\" if bateria >= 50 else \"BAIXA\" e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Em Python, A if condicao else B devolve A quando a condição é verdadeira e B quando é falsa."]},
                {"titulo": "História e contexto", "paragrafos": ["A variável bateria vale 82. Gere o rótulo rápido para o indicador."]},
                {"titulo": "Exemplo neutro", "exemplo": 'nota = 8\nres = "Aprovado" if nota >= 6 else "Recuperacao"\nprint(res)'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Avalie bateria >= 50 com expressão ternária e imprima com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Indicador definido! Energia atual: {energia}.",
            "dicas": ["Escreva status = \"OK\" if bateria >= 50 else \"BAIXA\" e print(status)."],
        },
        {
            "titulo": "Converter booleano online em rótulo",
            "objetivo": "Use ternário com a variável online e exiba o texto resultante com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Expressões ternárias são ótimas para transformar valores True/False em textos legíveis."]},
                {"titulo": "História e contexto", "paragrafos": ["A variável online está como False. Exiba \"Ativo\" ou \"Inativo\"."]},
                {"titulo": "Exemplo neutro", "exemplo": 'ligado = True\nmsg = "ON" if ligado else "OFF"\nprint(msg)'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Use ternário testando online e imprima com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Rótulo booleano exibido! Energia atual: {energia}.",
            "dicas": ["Use \"Ativo\" if online else \"Inativo\" dentro de print()."],
        },
    ],
}