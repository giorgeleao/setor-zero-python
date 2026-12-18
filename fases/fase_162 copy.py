# -*- coding: utf-8 -*-
"""Fase 162 — Verificar ocorrência e contar subtextos em strings."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "log": "OK-ERR-OK-ERR-OK"}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Conte quantas vezes 'ERR' aparece em log usando log.count('ERR') e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "log": "OK-ERR-OK-ERR-OK"}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Verifique se 'ERR' está em log usando 'ERR' in log e exiba o booleano com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 162,
    "titulo": "Varredura de Log",
    "conceito_logica": "Verificar presença (in) e contar ocorrências de subtextos com .count()",
    "boas_vindas_aria": "Fase 162: .count() mede a frequência de um padrão dentro de uma string de log.",
    "missoes": [
        {
            "titulo": "Contar ocorrências de 'ERR' em log com .count()",
            "objetivo": "Use print(log.count(\"ERR\")) para exibir quantas vezes \"ERR\" aparece.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O método texto.count(sub) devolve quantas vezes a substring sub aparece em texto."]},
                {"titulo": "História e contexto", "paragrafos": ["Inspecione log = \"OK-ERR-OK-ERR-OK\" e conte os registros \"ERR\"."]},
                {"titulo": "Exemplo neutro", "exemplo": 'msg = "A-B-A-C"\nprint(msg.count("A"))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba log.count(\"ERR\") usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Ocorrências de 'ERR' contadas! Energia atual: {energia}.",
            "dicas": ["Escreva print(log.count(\"ERR\"))."],
        },
        {
            "titulo": "Verificar presença de 'ERR' em log com 'in'",
            "objetivo": "Use print(\"ERR\" in log) para exibir True ou False.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O operador in verifica de forma direta se um subtexto existe dentro de uma string."]},
                {"titulo": "História e contexto", "paragrafos": ["Confirme se há ocorrência de \"ERR\" dentro de log."]},
                {"titulo": "Exemplo neutro", "exemplo": 'msg = "A-B-C"\nprint("B" in msg)'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba \"ERR\" in log usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Presença de 'ERR' verificada! Energia atual: {energia}.",
            "dicas": ["Escreva print(\"ERR\" in log)."],
        },
    ],
}
