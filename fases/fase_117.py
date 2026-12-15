# -*- coding: utf-8 -*-
"""Fase 117 — Formatar códigos numéricos com zeros à esquerda usando .zfill()."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "codigo": "7"}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Use codigo.zfill(3) (ou similar) e exiba o código formatado com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "ids": [3, 14, 105]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Formate cada id de ids com .zfill(3) usando str(i).zfill(3) e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 117,
    "titulo": "Códigos Padronizados",
    "conceito_logica": "Completar textos com zeros à esquerda usando .zfill(largura)",
    "boas_vindas_aria": "Fase 117: .zfill(3) garante códigos com três dígitos, como '007'.",
    "missoes": [
        {
            "titulo": "Formatar codigo = '7' com três dígitos",
            "objetivo": "Use print(codigo.zfill(3)) para exibir o código com zeros à esquerda.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O método texto.zfill(largura) preenche zeros à esquerda até atingir o tamanho desejado."]},
                {"titulo": "História e contexto", "paragrafos": ["Padronize codigo = \"7\" para exibir com 3 dígitos."]},
                {"titulo": "Exemplo neutro", "exemplo": 'num = "4"\nprint(num.zfill(3))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Use codigo.zfill(3) e imprima com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Código padronizado com .zfill()! Energia atual: {energia}.",
            "dicas": ["Escreva print(codigo.zfill(3))."],
        },
        {
            "titulo": "Padronizar lista de números inteiros com zfill(3)",
            "objetivo": "Use [str(n).zfill(3) for n in ids] e exiba a lista formatada com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Converter um número com str(n) permite aplicar .zfill(3) em cada item de uma lista numérica."]},
                {"titulo": "História e contexto", "paragrafos": ["Padronize ids = [3, 14, 105] com três dígitos cada."]},
                {"titulo": "Exemplo neutro", "exemplo": "ns = [2, 25]\nprint([str(x).zfill(3) for x in ns])"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Formate cada número de ids com str(n).zfill(3) e exiba com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Lista de códigos formatada! Energia atual: {energia}.",
            "dicas": ["Use [str(n).zfill(3) for n in ids] dentro de print()."],
        },
    ],
}