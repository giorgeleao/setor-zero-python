# -*- coding: utf-8 -*-
"""Fase 125 — Acessar e atualizar valores dentro de dicionários aninhados."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "rede": {
            "norte": {"carga": 85, "ativa": True},
            "sul": {"carga": 40, "ativa": False},
        },
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Acesse rede['norte']['carga'] (ou similar) e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "rede": {
            "norte": {"carga": 85, "ativa": True},
            "sul": {"carga": 40, "ativa": False},
        },
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Atualize rede['sul']['ativa'] = True (ou altere uma carga) e exiba rede com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 125,
    "titulo": "Árvore de Subestações",
    "conceito_logica": "Navegar e modificar chaves em dicionários aninhados dic[c1][c2]",
    "boas_vindas_aria": "Fase 125: cada colchete em dic[c1][c2] desce um nível dentro da estrutura.",
    "missoes": [
        {
            "titulo": "Ler carga da subestação 'norte'",
            "objetivo": "Use print(rede[\"norte\"][\"carga\"]) para exibir o valor aninhado.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Em dicionários dentro de dicionários, encadear chaves dic[chave_externa][chave_interna] acessa o dado interno."]},
                {"titulo": "História e contexto", "paragrafos": ["O dicionário rede guarda subestações com \"carga\" e \"ativa\"."]},
                {"titulo": "Exemplo neutro", "exemplo": 'mapa = {"a": {"pts": 15}}\nprint(mapa["a"]["pts"])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba rede[\"norte\"][\"carga\"] usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Leitura aninhada concluída! Energia atual: {energia}.",
            "dicas": ["Escreva print(rede[\"norte\"][\"carga\"])."],
        },
        {
            "titulo": "Ativar subestação 'sul' no dicionário aninhado",
            "objetivo": "Faça rede[\"sul\"][\"ativa\"] = True e exiba rede com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Atribuir a dic[chave_externa][chave_interna] modifica o campo interno no lugar."]},
                {"titulo": "História e contexto", "paragrafos": ["Marque \"ativa\" como True dentro de rede[\"sul\"] e mostre o dicionário."]},
                {"titulo": "Exemplo neutro", "exemplo": 'mapa = {"a": {"ok": False}}\nmapa["a"]["ok"] = True\nprint(mapa)'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina rede[\"sul\"][\"ativa\"] = True e imprima rede com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Estado interno atualizado! Energia atual: {energia}.",
            "dicas": ["Faça rede[\"sul\"][\"ativa\"] = True e chame print(rede)."],
        },
    ],
}