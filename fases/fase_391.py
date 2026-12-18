# -*- coding: utf-8 -*-
"""Fase 391 — Montar dicionário de ocorrências a partir de texto."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "log": "OK ERR OK OK ERR"}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Monte {t: log.split().count(t) for t in set(log.split())} e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "log": "OK ERR OK OK ERR"}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba log.split().count('OK') com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 391,
    "titulo": "Frequência de Log",
    "conceito_logica": "Contar ocorrências de tokens em texto com .split(), set() e .count()",
    "boas_vindas_aria": "Fase 391: resumir eventos em um mapa facilita auditar falhas da rede.",
    "missoes": [
        {
            "titulo": "Contar cada token distinto de log em um dicionário",
            "objetivo": "Use print({t: log.split().count(t) for t in set(log.split())}) para exibir o resumo.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Combinar set(log.split()) com .count(t) gera a frequência de cada token em um dicionário."]},
                {"titulo": "História e contexto", "paragrafos": ["Resuma as ocorrências de log = \"OK ERR OK OK ERR\"."]},
                {"titulo": "Exemplo neutro", "exemplo": 'txt = "A B A"\nprint({w: txt.split().count(w) for w in set(txt.split())})'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba {t: log.split().count(t) for t in set(log.split())} usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Mapa de frequência gerado! Energia atual: {energia}.",
            "dicas": ["Escreva print({t: log.split().count(t) for t in set(log.split())})."],
        },
        {
            "titulo": "Consultar quantas vezes 'OK' aparece em log",
            "objetivo": "Use print(log.split().count(\"OK\")) para exibir o total de 'OK'.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Chamar .count(\"OK\") sobre log.split() retorna direto o número de sucessos."]},
                {"titulo": "História e contexto", "paragrafos": ["Conte quantos tokens 'OK' existem em log."]},
                {"titulo": "Exemplo neutro", "exemplo": 'txt = "A B A"\nprint(txt.split().count("A"))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba log.split().count(\"OK\") usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Total de 'OK' exibido! Energia atual: {energia}.",
            "dicas": ["Escreva print(log.split().count(\"OK\"))."],
        },
    ],
}
