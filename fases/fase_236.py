# -*- coding: utf-8 -*-
"""Fase 236 — Contar caracteres específicos em textos com sum() e .lower()."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "texto": "Setor Zero Ativo", "alvo": "e"}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Conte quantas vezes alvo ('e') aparece em texto.lower() e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "texto": "Setor Zero Ativo", "alvo": "e"}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Use sum(1 for ch in texto.lower() if ch == alvo.lower()) e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 236,
    "titulo": "Contagem de Letras",
    "conceito_logica": "Normalizar caixa com .lower() e contar ocorrências de caractere em string",
    "boas_vindas_aria": "Fase 236: converter para .lower() evita que maiúsculas e minúsculas escapem da contagem.",
    "missoes": [
        {
            "titulo": "Contar alvo ('e') em texto.lower() usando .count()",
            "objetivo": "Use print(texto.lower().count(alvo.lower())) para exibir a contagem.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Aplicar .lower() em texto e em alvo padroniza a comparação sem diferenciar maiúsculas de minúsculas."]},
                {"titulo": "História e contexto", "paragrafos": ["Conte quantas ocorrências de alvo = \"e\" existem em texto = \"Setor Zero Ativo\"."]},
                {"titulo": "Exemplo neutro", "exemplo": 's = "Alpha Beta"\nprint(s.lower().count("a"))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba texto.lower().count(alvo.lower()) usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Ocorrências de caractere contadas! Energia atual: {energia}.",
            "dicas": ["Escreva print(texto.lower().count(alvo.lower()))."],
        },
        {
            "titulo": "Contar caracteres iguais a alvo.lower() com sum() e gerador",
            "objetivo": "Use print(sum(1 for ch in texto.lower() if ch == alvo.lower())) para exibir a contagem.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Percorrer cada caractere ch em texto.lower() e somar 1 quando ch == alvo.lower() também conta ocorrências."]},
                {"titulo": "História e contexto", "paragrafos": ["Confirme a contagem de \"e\" em texto percorrendo os caracteres."]},
                {"titulo": "Exemplo neutro", "exemplo": 's = "Alpha Beta"\nprint(sum(1 for c in s.lower() if c == "a"))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sum(1 for ch in texto.lower() if ch == alvo.lower()) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Contagem caractere a caractere concluída! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(1 for ch in texto.lower() if ch == alvo.lower()))."],
        },
    ],
}
