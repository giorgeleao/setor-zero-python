# -*- coding: utf-8 -*-
"""Fase 32 — Separar e unir textos com .split() e .join()."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "linha": "Norte;Sul;Leste"}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Divida linha usando .split(';') e exiba a lista com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "partes": ["Setor", "Zero", "OK"]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Una a lista partes em uma string com '-'.join(partes) e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 32,
    "titulo": "Parser de Telemetria",
    "conceito_logica": "Quebrar textos em listas com .split() e unir com .join()",
    "boas_vindas_aria": "Fase 32: .split() transforma texto em lista e .join() faz o caminho inverso.",
    "missoes": [
        {
            "titulo": "Separar campos com .split(';')",
            "objetivo": "Use linha.split(';') e exiba a lista resultante com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O método .split(separador) quebra um texto nos pontos do separador e devolve uma lista."]},
                {"titulo": "História e contexto", "paragrafos": ["A leitura chegou como linha = \"Norte;Sul;Leste\"."]},
                {"titulo": "Exemplo neutro", "exemplo": 'csv = "A,B,C"\nprint(csv.split(","))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Separe linha pelo ponto e vírgula e imprima com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Campos separados! Energia atual: {energia}.",
            "dicas": ["Escreva print(linha.split(\";\"))."],
        },
        {
            "titulo": "Unir palavras com .join()",
            "objetivo": "Use \"-\".join(partes) e exiba o texto unido com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O método separador.join(lista) junta itens de texto de uma lista usando o separador escolhido."]},
                {"titulo": "História e contexto", "paragrafos": ["A lista partes contém [\"Setor\", \"Zero\", \"OK\"]. Gere um código único ligado por hífen."]},
                {"titulo": "Exemplo neutro", "exemplo": 'itens = ["Rede", "Ativa"]\nprint("_".join(itens))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Una partes com \"-\" usando .join() e exiba com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Identificador montado! Energia atual: {energia}.",
            "dicas": ["Use \"-\".join(partes) dentro de print()."],
        },
    ],
}