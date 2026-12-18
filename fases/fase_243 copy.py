# -*- coding: utf-8 -*-
"""Fase 243 — Contar frequências em dicionário usando .get(k, 0) + 1."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "tipos": ["A", "B", "A", "C", "A", "B"],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Conte frequências em freq usando freq[t] = freq.get(t, 0) + 1 e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "tipos": ["A", "B", "A", "C", "A", "B"],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Monte freq e exiba a contagem da chave 'A' com freq['A'] e print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 243,
    "titulo": "Contador de Frequência",
    "conceito_logica": "Acumular contagem por categoria em dicionário com .get(chave, 0) + 1",
    "boas_vindas_aria": "Fase 243: freq[t] = freq.get(t, 0) + 1 inicializa automaticamente em 0 quando t aparece pela primeira vez.",
    "missoes": [
        {
            "titulo": "Contar frequência de cada item em tipos dentro de freq",
            "objetivo": "Use freq = {} e no for t in tipos: faça freq[t] = freq.get(t, 0) + 1; exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A expressão freq.get(t, 0) + 1 pega o valor atual de t (ou 0 se novo) e soma 1."]},
                {"titulo": "História e contexto", "paragrafos": ["Conte quantas vezes cada letra aparece em tipos = [\"A\", \"B\", \"A\", \"C\", \"A\", \"B\"]."]},
                {"titulo": "Exemplo neutro", "exemplo": 'xs = ["x", "y", "x"]\ncont = {}\nfor item in xs:\n    cont[item] = cont.get(item, 0) + 1\nprint(cont)'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Monte freq percorrendo tipos e imprima freq com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Frequências contabilizadas no dicionário! Energia atual: {energia}.",
            "dicas": ["Use freq[t] = freq.get(t, 0) + 1 dentro do laço for t in tipos:."],
        },
        {
            "titulo": "Exibir a frequência da chave 'A' após montar freq",
            "objetivo": "Monte freq e exiba print(freq[\"A\"]).",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Após preencher o dicionário de frequências, ler freq[\"A\"] recupera o total da chave \"A\"."]},
                {"titulo": "História e contexto", "paragrafos": ["Mostre quantas vezes \"A\" apareceu em tipos."]},
                {"titulo": "Exemplo neutro", "exemplo": 'xs = ["x", "y", "x"]\ncont = {}\nfor item in xs:\n    cont[item] = cont.get(item, 0) + 1\nprint(cont["x"])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Monte freq e imprima freq[\"A\"] com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Frequência da chave 'A' exibida! Energia atual: {energia}.",
            "dicas": ["Monte freq e chame print(freq[\"A\"])."],
        },
    ],
}
