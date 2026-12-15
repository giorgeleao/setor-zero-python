# -*- coding: utf-8 -*-
"""Fase 83 — Remover chaves com segurança de dicionários usando .pop()."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "pacote": {"id": 9, "debug": True, "ok": True}}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Remova 'debug' com pacote.pop('debug', None) e exiba pacote ou o valor removido com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "pacote": {"id": 9, "ok": True}}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Use pacote.pop('inexistente', 'padrao') para evitar erro e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 83,
    "titulo": "Limpeza de Chaves",
    "conceito_logica": "Remover chaves de dicionários com .pop(chave, padrao) sem KeyError",
    "boas_vindas_aria": "Fase 83: .pop() remove uma chave e devolve seu valor; passar um padrão evita erro se não existir.",
    "missoes": [
        {
            "titulo": "Remover chave 'debug' com .pop()",
            "objetivo": "Use pacote.pop(\"debug\", None) e exiba pacote com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O método dicionario.pop(chave, padrao) retira a chave do dicionário se ela existir."]},
                {"titulo": "História e contexto", "paragrafos": ["Retire a chave \"debug\" antes de enviar pacote = {\"id\": 9, \"debug\": True, \"ok\": True}."]},
                {"titulo": "Exemplo neutro", "exemplo": 'd = {"a": 1, "temp": 2}\nd.pop("temp", None)\nprint(d)'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Remova \"debug\" de pacote com .pop() e imprima pacote com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Chave removida com segurança! Energia atual: {energia}.",
            "dicas": ["Chame pacote.pop(\"debug\", None) e depois print(pacote)."],
        },
        {
            "titulo": "Usar valor padrão em .pop() para chave ausente",
            "objetivo": "Use print(pacote.pop(\"extra\", \"ausente\")) para testar chave que não está no dicionário.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Quando a chave não existe no dicionário e você informa o segundo argumento, .pop() devolve esse valor padrão em vez de falhar."]},
                {"titulo": "História e contexto", "paragrafos": ["Consulte e remova com segurança a chave \"extra\" em pacote."]},
                {"titulo": "Exemplo neutro", "exemplo": 'd = {"a": 1}\nprint(d.pop("z", "sem_z"))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Use pacote.pop(\"extra\", \"ausente\") e exiba com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Fallback de .pop() verificado! Energia atual: {energia}.",
            "dicas": ["Passe o valor padrão como segundo argumento dentro de .pop()."],
        },
    ],
}