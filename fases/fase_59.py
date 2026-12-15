# -*- coding: utf-8 -*-
"""Fase 59 — Compreender escopo local e global em funções."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "multiplicador": 3}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Crie uma função que use um parâmetro ou variável interna e retorne o resultado para print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "multiplicador": 3}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Use multiplicador fora da função (ou como argumento) e exiba o resultado com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 59,
    "titulo": "Fronteira de Escopo",
    "conceito_logica": "Diferenciar variáveis criadas dentro de funções (local) de variáveis externas",
    "boas_vindas_aria": "Fase 59: variáveis criadas dentro de def vivem naquele bloco; use return para levar o valor adiante.",
    "missoes": [
        {
            "titulo": "Devolver cálculo local via return",
            "objetivo": "Defina uma função com variável interna e return, chame-a e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Variáveis criadas dentro de uma função são locais a ela; usar return devolve o valor para quem chamou."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule um valor interno na função e retorne-o para exibir no painel."]},
                {"titulo": "Exemplo neutro", "exemplo": "def calcular(x):\n    bonus = 10\n    return x + bonus\n\nprint(calcular(5))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Crie uma função com variável local e return, chame-a e imprima com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Retorno de escopo local verificado! Energia atual: {energia}.",
            "dicas": ["Use return dentro da função e chame print(sua_funcao(...))."],
        },
        {
            "titulo": "Combinar valor externo com função",
            "objetivo": "Use multiplicador = 3 junto a uma função e exiba o resultado final com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Passar variáveis externas como argumentos para funções é a forma mais clara e previsível de trabalhar."]},
                {"titulo": "História e contexto", "paragrafos": ["A variável multiplicador vale 3. Use-a com sua função e mostre o resultado."]},
                {"titulo": "Exemplo neutro", "exemplo": "fator = 2\ndef dobrar(v):\n    return v * 2\n\nprint(dobrar(10) * fator)"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Use multiplicador no cálculo com a função e exiba o resultado com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Escopo combinado com sucesso! Energia atual: {energia}.",
            "dicas": ["Multiplique ou passe multiplicador e imprima com print()."],
        },
    ],
}