# -*- coding: utf-8 -*-
"""Fase 307 — Contar ocorrências de caracteres ou trechos com .count()."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "trama": "1-0-1-1-0-1", "alvo": "1"}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Conte quantas vezes alvo aparece em trama com trama.count(alvo) e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "tramas": ["1-0-1", "0-0-1", "1-1-1"], "alvo": "1"}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Some t.count(alvo) em todas as tramas com sum(t.count(alvo) for t in tramas) e print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 307,
    "titulo": "Contagem em Trama",
    "conceito_logica": "Contar ocorrências em strings isoladas e em lotes usando .count()",
    "boas_vindas_aria": "Fase 307: .count(alvo) conta quantas vezes o padrão aparece sem precisar escrever um laço manual.",
    "missoes": [
        {
            "titulo": "Contar ocorrências de alvo ('1') em trama com .count()",
            "objetivo": "Use print(trama.count(alvo)) para exibir a contagem.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O método .count(alvo) retorna o número de ocorrências não sobrepostas de alvo em trama."]},
                {"titulo": "História e contexto", "paragrafos": ["Conte quantos \"1\" existem em trama = \"1-0-1-1-0-1\"."]},
                {"titulo": "Exemplo neutro", "exemplo": 's = "a-b-a"\nprint(s.count("a"))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba trama.count(alvo) usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Ocorrências contadas com .count()! Energia atual: {energia}.",
            "dicas": ["Escreva print(trama.count(alvo))."],
        },
        {
            "titulo": "Somar ocorrências de alvo ('1') em todas as tramas",
            "objetivo": "Use print(sum(t.count(alvo) for t in tramas)) para exibir o total.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Aplicar t.count(alvo) dentro de sum() consolida a frequência de um símbolo em várias linhas."]},
                {"titulo": "História e contexto", "paragrafos": ["Some quantas vezes \"1\" aparece em tramas = [\"1-0-1\", \"0-0-1\", \"1-1-1\"]."]},
                {"titulo": "Exemplo neutro", "exemplo": 'xs = ["a-b", "a-a"]\nprint(sum(x.count("a") for x in xs))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sum(t.count(alvo) for t in tramas) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Total de ocorrências nas tramas calculado! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(t.count(alvo) for t in tramas))."],
        },
    ],
}
