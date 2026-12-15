# -*- coding: utf-8 -*-
"""Fase 88 — Passar funções como argumento para outras funções."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "valor": 12}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Crie uma função que receba outra função e um valor, aplique-a e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "nums": [2, 5, 8]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Crie uma função de transformação e aplique em nums exibindo com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 88,
    "titulo": "Funções de Ordem Superior",
    "conceito_logica": "Tratar funções como valores e passá-las como argumento",
    "boas_vindas_aria": "Fase 88: em Python, funções são objetos — você pode passar uma função para dentro de outra.",
    "missoes": [
        {
            "titulo": "Aplicar uma função passada como argumento",
            "objetivo": "Defina aplicar(fn, x) retornando fn(x), def dobro(n): return n * 2 e imprima aplicar(dobro, valor).",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Uma função pode receber outra função como parâmetro e chamá-la lá dentro passando o valor."]},
                {"titulo": "História e contexto", "paragrafos": ["Aplique uma operação configurável sobre valor = 12."]},
                {"titulo": "Exemplo neutro", "exemplo": "def executar(op, v):\n    return op(v)\n\ndef triplo(x):\n    return x * 3\n\nprint(executar(triplo, 4))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina a função que recebe outra função, chame-a com valor e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Função passada como argumento executada! Energia atual: {energia}.",
            "dicas": ["Passe o nome da função sem parênteses (ex.: dobro) como argumento."],
        },
        {
            "titulo": "Transformar lista com função auxiliar",
            "objetivo": "Defina uma função de cálculo e use list comprehension para aplicar em nums exibindo com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Combinar uma função auxiliar com [func(x) for x in lista] mantém o código legível e modular."]},
                {"titulo": "História e contexto", "paragrafos": ["Transforme cada número de nums = [2, 5, 8] usando sua função e exiba o resultado."]},
                {"titulo": "Exemplo neutro", "exemplo": "def mais_um(n):\n    return n + 1\n\nxs = [1, 2, 3]\nprint([mais_um(x) for x in xs])"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina a função e aplique em nums exibindo com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Transformação com função auxiliar concluída! Energia atual: {energia}.",
            "dicas": ["Use [sua_funcao(n) for n in nums] dentro de print()."],
        },
    ],
}