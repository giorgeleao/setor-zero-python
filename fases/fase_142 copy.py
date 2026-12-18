# -*- coding: utf-8 -*-
"""Fase 142 — Dividir textos com .split() e unir coleções com .join()."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "rota": "N1-N2-N3-N4"}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Divida rota usando rota.split('-') e exiba a lista com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "nos": ["N1", "N2", "N3"]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Una nos com ' -> ' usando ' -> '.join(nos) e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 142,
    "titulo": "Separar e Unir",
    "conceito_logica": "Quebrar strings por separador com .split() e juntar com .join()",
    "boas_vindas_aria": "Fase 142: .split() transforma texto em lista e .join() monta um texto limpo a partir de uma lista.",
    "missoes": [
        {
            "titulo": "Dividir rota pelo separador '-'",
            "objetivo": "Use print(rota.split(\"-\")) para exibir os trechos da rota.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O método texto.split(sep) divide a string em uma lista usando sep como delimitador."]},
                {"titulo": "História e contexto", "paragrafos": ["Separe os trechos de rota = \"N1-N2-N3-N4\"."]},
                {"titulo": "Exemplo neutro", "exemplo": 'codigo = "A-B-C"\nprint(codigo.split("-"))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba rota.split(\"-\") usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Rota dividida em lista! Energia atual: {energia}.",
            "dicas": ["Escreva print(rota.split(\"-\"))."],
        },
        {
            "titulo": "Unir nos com ' -> ' usando .join()",
            "objetivo": "Use print(\" -> \".join(nos)) para exibir o caminho conectado.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Em separador.join(lista), o separador vem antes do ponto e junta todos os elementos da lista."]},
                {"titulo": "História e contexto", "paragrafos": ["Conecte nos = [\"N1\", \"N2\", \"N3\"] com \" -> \"."]},
                {"titulo": "Exemplo neutro", "exemplo": 'partes = ["X", "Y"]\nprint(" | ".join(partes))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba \" -> \".join(nos) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Caminho unido com .join()! Energia atual: {energia}.",
            "dicas": ["Escreva print(\" -> \".join(nos))."],
        },
    ],
}