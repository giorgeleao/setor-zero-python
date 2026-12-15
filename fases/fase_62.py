# -*- coding: utf-8 -*-
"""Fase 62 — Usar argumentos nomeados e **kwargs em funções."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0)}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Chame uma função usando argumentos nomeados (ex.: nome=valor) e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0)}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina uma função com **kwargs, passe pares chave=valor e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 62,
    "titulo": "Parâmetros Nomeados",
    "conceito_logica": "Passar argumentos nomeados e capturar pares com **kwargs",
    "boas_vindas_aria": "Fase 62: nomear argumentos deixa a chamada mais clara e **kwargs reúne pares extras.",
    "missoes": [
        {
            "titulo": "Chamar função com argumentos nomeados",
            "objetivo": "Defina uma função com dois parâmetros e chame-a informando o nome de cada argumento.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Argumentos nomeados (como func(potencia=80, setor='Sul')) deixam explícito o papel de cada valor."]},
                {"titulo": "História e contexto", "paragrafos": ["Configure uma chamada legível para o despacho de energia da Cidade 02."]},
                {"titulo": "Exemplo neutro", "exemplo": 'def montar(prefixo, codigo):\n    return f"{prefixo}-{codigo}"\n\nprint(montar(prefixo="SZ", codigo=50))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Crie uma função, chame com argumentos nomeados e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Chamada nomeada concluída! Energia atual: {energia}.",
            "dicas": ["Escreva nome_parametro=valor na chamada da função."],
        },
        {
            "titulo": "Receber pares extras com **kwargs",
            "objetivo": "Defina def ficha(**kwargs):, chame com chave=valor e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Com **kwargs na definição da função, os argumentos nomeados extras chegam como um dicionário."]},
                {"titulo": "História e contexto", "paragrafos": ["Monte um registro dinâmico aceitando campos chave=valor na chamada."]},
                {"titulo": "Exemplo neutro", "exemplo": 'def resumo(**dados):\n    return dados\n\nprint(resumo(canal=2, ok=True))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina uma função com **kwargs, chame-a e mostre o resultado com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "**kwargs processado com sucesso! Energia atual: {energia}.",
            "dicas": ["Use dois asteriscos (**kwargs) na assinatura da função."],
        },
    ],
}