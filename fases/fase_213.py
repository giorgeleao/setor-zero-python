# -*- coding: utf-8 -*-
"""Fase 213 — Separar e unir tokens de texto com split() e join()."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "comando": "ATIVAR SETOR 05"}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Divida comando com comando.split() e exiba a lista de partes com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "comando": "ATIVAR SETOR 05"}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Una as partes de comando.split() com '-' usando '-'.join(...) e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 213,
    "titulo": "Tokens de Comando",
    "conceito_logica": "Quebrar strings em palavras com split() e recombinar separadores com join()",
    "boas_vindas_aria": "Fase 213: split() fatia o texto em palavras e join() monta o formato padronizado de saída.",
    "missoes": [
        {
            "titulo": "Separar comando em palavras com comando.split()",
            "objetivo": "Use print(comando.split()) para exibir a lista de palavras.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O método .split() sem argumentos separa a string pelos espaços em branco e devolve uma lista."]},
                {"titulo": "História e contexto", "paragrafos": ["Quebre comando = \"ATIVAR SETOR 05\" em suas palavras."]},
                {"titulo": "Exemplo neutro", "exemplo": 'frase = "MODO SEGURO ON"\nprint(frase.split())'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba comando.split() usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Comando dividido em lista de palavras! Energia atual: {energia}.",
            "dicas": ["Escreva print(comando.split())."],
        },
        {
            "titulo": "Unir palavras de comando.split() com '-'",
            "objetivo": "Use print(\"-\".join(comando.split())) para exibir as palavras ligadas por '-'.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O método \"-\".join(lista) junta os elementos de uma lista de strings usando \"-\" como separador."]},
                {"titulo": "História e contexto", "paragrafos": ["Junte as palavras de comando separando por \"-\"."]},
                {"titulo": "Exemplo neutro", "exemplo": 'frase = "MODO SEGURO ON"\nprint("-".join(frase.split()))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba \"-\".join(comando.split()) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Palavras unidas com separador '-'! Energia atual: {energia}.",
            "dicas": ["Escreva print(\"-\".join(comando.split()))."],
        },
    ],
}
