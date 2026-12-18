# -*- coding: utf-8 -*-
"""Fase 144 — Contar frequências de itens em um dicionário com .get()."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "eventos": ["ok", "alerta", "ok", "ok", "alerta"],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Monte um dicionário de contagem para eventos usando .get(ev, 0) + 1 e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "eventos": ["ok", "alerta", "ok", "ok", "alerta"],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Conte quantas vezes 'ok' apareceu em eventos e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 144,
    "titulo": "Contador de Frequência",
    "conceito_logica": "Acumular ocorrências por chave usando contagem[k] = contagem.get(k, 0) + 1",
    "boas_vindas_aria": "Fase 144: contar ocorrências em dicionário resume grandes listas em um mapa compacto.",
    "missoes": [
        {
            "titulo": "Montar dicionário de frequência de eventos",
            "objetivo": "Use um laço for com contagem[ev] = contagem.get(ev, 0) + 1 e exiba contagem com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Fazer contagem[ev] = contagem.get(ev, 0) + 1 cria a chave com 0 na primeira vez e soma 1 a cada ocorrência."]},
                {"titulo": "História e contexto", "paragrafos": ["Conte quantas vezes cada evento ocorre em eventos = [\"ok\", \"alerta\", \"ok\", \"ok\", \"alerta\"]."]},
                {"titulo": "Exemplo neutro", "exemplo": 'itens = ["x", "y", "x"]\nfreq = {}\nfor i in itens:\n    freq[i] = freq.get(i, 0) + 1\nprint(freq)'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Monte o dicionário de contagem de eventos e imprima com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Mapa de frequências gerado! Energia atual: {energia}.",
            "dicas": ["Inicialize freq = {} e faça freq[ev] = freq.get(ev, 0) + 1 dentro do for."],
        },
        {
            "titulo": "Exibir quantidade de ocorrências de 'ok'",
            "objetivo": "Monte o dicionário de contagem e exiba print(contagem.get(\"ok\", 0)).",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Depois de montar o dicionário de frequência, acessar contagem.get(\"ok\", 0) lê o total daquele evento."]},
                {"titulo": "História e contexto", "paragrafos": ["Mostre quantas vezes \"ok\" apareceu em eventos."]},
                {"titulo": "Exemplo neutro", "exemplo": 'itens = ["a", "b", "a"]\nfreq = {}\nfor i in itens:\n    freq[i] = freq.get(i, 0) + 1\nprint(freq.get("a", 0))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Conte os eventos e imprima o total de \"ok\" com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Contagem de 'ok' exibida! Energia atual: {energia}.",
            "dicas": ["Após preencher contagem, exiba contagem.get(\"ok\", 0) com print()."],
        },
    ],
}