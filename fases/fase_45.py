# -*- coding: utf-8 -*-
"""Fase 45 — Contar frequências por categoria usando dicionário."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "eventos": ["OK", "ERRO", "OK", "AVISO", "OK"]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Monte um dicionário de contagem para eventos e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "contagem": {"OK": 3, "ERRO": 1, "AVISO": 1}}


def _ver_m2(arvore, saida, env, ini):
    linhas = [ln for ln in saida.splitlines() if ln.strip()]
    if len(linhas) < 2:
        return "Percorra contagem.items() e exiba cada categoria e quantidade com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 45,
    "titulo": "Histograma de Eventos",
    "conceito_logica": "Agrupar e contar ocorrências por chave em um dicionário",
    "boas_vindas_aria": "Fase 45: contar quantas vezes cada categoria aparece é essencial na análise de dados.",
    "missoes": [
        {
            "titulo": "Contar frequência de cada evento",
            "objetivo": "Crie um dicionário vazio freq = {}, conte cada item de eventos e exiba print(freq).",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Com freq[item] = freq.get(item, 0) + 1 dentro de um laço for, você conta todas as categorias de uma vez."]},
                {"titulo": "História e contexto", "paragrafos": ["A lista eventos registrou [\"OK\", \"ERRO\", \"OK\", \"AVISO\", \"OK\"]."]},
                {"titulo": "Exemplo neutro", "exemplo": 'tags = ["A", "B", "A"]\nc = {}\nfor t in tags:\n    c[t] = c.get(t, 0) + 1\nprint(c)'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Monte o dicionário de contagem para eventos e imprima com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Frequências calculadas! Energia atual: {energia}.",
            "dicas": ["Use freq[ev] = freq.get(ev, 0) + 1 dentro do for."],
        },
        {
            "titulo": "Exibir resumo formatado do dicionário",
            "objetivo": "Percorra contagem.items() e imprima cada chave e valor com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Após agrupar dados em um dicionário, .items() permite gerar um relatório linha por linha."]},
                {"titulo": "História e contexto", "paragrafos": ["Exiba cada categoria de contagem = {\"OK\": 3, \"ERRO\": 1, \"AVISO\": 1}."]},
                {"titulo": "Exemplo neutro", "exemplo": 'res = {"X": 2, "Y": 5}\nfor k, v in res.items():\n    print(f"{k}: {v}")'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Percorra contagem.items() e imprima cada par com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Resumo exibido! Energia atual: {energia}.",
            "dicas": ["Use for k, v in contagem.items(): e print(f\"{k}: {v}\")."],
        },
    ],
}