# -*- coding: utf-8 -*-
"""Fase 266 — Detectar palavras-chave em mensagens com in e .lower()."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "msg": "Alerta CRITICO no Setor 06",
        "termo": "critico",
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Verifique termo.lower() in msg.lower() e exiba True ou False com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "msgs": ["OK normal", "FALHA critica", "Aviso leve"],
        "termo": "critica",
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Conte quantas mensagens contêm termo.lower() com sum(1 for m in msgs if termo.lower() in m.lower()) e print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 266,
    "titulo": "Busca em Log",
    "conceito_logica": "Detectar e contar termos em textos sem diferenciar maiúsculas/minúsculas",
    "boas_vindas_aria": "Fase 266: normalizar ambos os lados com .lower() garante buscas confiáveis nos logs.",
    "missoes": [
        {
            "titulo": "Verificar se termo ('critico') aparece em msg ignorando caixa",
            "objetivo": "Use print(termo.lower() in msg.lower()) para exibir True ou False.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Comparar termo.lower() in msg.lower() encontra a palavra mesmo que esteja em maiúsculas no log."]},
                {"titulo": "História e contexto", "paragrafos": ["Verifique se termo = \"critico\" está presente em msg = \"Alerta CRITICO no Setor 06\"."]},
                {"titulo": "Exemplo neutro", "exemplo": 'frase = "Erro GRAVE"\nprint("grave" in frase.lower())'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba termo.lower() in msg.lower() usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Busca no log concluída! Energia atual: {energia}.",
            "dicas": ["Escreva print(termo.lower() in msg.lower())."],
        },
        {
            "titulo": "Contar mensagens em msgs que contêm termo ('critica')",
            "objetivo": "Use print(sum(1 for m in msgs if termo.lower() in m.lower())) para exibir a contagem.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Somar 1 para cada mensagem que contém termo.lower() contabiliza ocorrências em um lote de logs."]},
                {"titulo": "História e contexto", "paragrafos": ["Conte quantas mensagens em msgs contêm \"critica\"."]},
                {"titulo": "Exemplo neutro", "exemplo": 'ls = ["ok", "ERRO grave"]\nprint(sum(1 for x in ls if "grave" in x.lower()))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sum(1 for m in msgs if termo.lower() in m.lower()) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Mensagens críticas contabilizadas! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(1 for m in msgs if termo.lower() in m.lower()))."],
        },
    ],
}
