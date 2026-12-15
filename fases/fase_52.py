# -*- coding: utf-8 -*-
"""Fase 52 — Acessar e atualizar dicionários dentro de dicionários."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "estacao": {
            "nome": "Estacao Central",
            "rede": {"tensao": 220, "frequencia": 60},
        },
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Acesse estacao['rede']['tensao'] (ou 'frequencia') e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "estacao": {
            "nome": "Estacao Central",
            "rede": {"tensao": 220, "frequencia": 60},
        },
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Atualize um valor dentro de estacao['rede'] e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 52,
    "titulo": "Painel Aninhado",
    "conceito_logica": "Navegar em dicionários dentro de dicionários com múltiplas chaves",
    "boas_vindas_aria": "Fase 52: dicionários podem conter outros dicionários para organizar dados em camadas.",
    "missoes": [
        {
            "titulo": "Ler chave de dicionário interno",
            "objetivo": "Use print(estacao[\"rede\"][\"tensao\"]) para mostrar a tensão da rede.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Para acessar um dado dentro de um dicionário aninhado, encadeamos chaves: dic[\"externa\"][\"interna\"]."]},
                {"titulo": "História e contexto", "paragrafos": ["O dicionário estacao guarda um sub-dicionário \"rede\" com \"tensao\" e \"frequencia\"."]},
                {"titulo": "Exemplo neutro", "exemplo": 'painel = {"sensor": {"temp": 24}}\nprint(painel["sensor"]["temp"])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba o valor de \"tensao\" dentro de estacao[\"rede\"] usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Leitura aninhada concluída! Energia atual: {energia}.",
            "dicas": ["Use dois pares de colchetes: estacao[\"rede\"][\"tensao\"]."],
        },
        {
            "titulo": "Atualizar valor em dicionário interno",
            "objetivo": "Altere estacao[\"rede\"][\"tensao\"] = 240 (ou outro valor) e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Você também pode modificar valores de dicionários internos atribuindo direto à chave aninhada."]},
                {"titulo": "História e contexto", "paragrafos": ["A rede da estação foi ajustada para nova tensão."]},
                {"titulo": "Exemplo neutro", "exemplo": 'painel = {"sensor": {"temp": 24}}\npainel["sensor"]["temp"] = 28\nprint(painel["sensor"]["temp"])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Atualize estacao[\"rede\"][\"tensao\"] e mostre o valor com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Parâmetro interno atualizado! Energia atual: {energia}.",
            "dicas": ["Atribua estacao[\"rede\"][\"tensao\"] = 240 e depois chame print()."],
        },
    ],
}