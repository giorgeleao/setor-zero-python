# -*- coding: utf-8 -*-
"""Fase 187 — Detectar duplicatas comparando len(lista) com len(set(lista))."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "tokens": ["T1", "T2", "T1", "T3"]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Verifique se há duplicatas com 'len(tokens) != len(set(tokens))' e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "tokens": ["T1", "T2", "T1", "T3"]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Calcule quantos itens repetidos existem (len(tokens) - len(set(tokens))) e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 187,
    "titulo": "Detector de Repetição",
    "conceito_logica": "Comparar len(lista) e len(set(lista)) para detectar e quantificar duplicatas",
    "boas_vindas_aria": "Fase 187: se len(lista) é maior que len(set(lista)), existem elementos repetidos na sequência.",
    "missoes": [
        {
            "titulo": "Verificar se tokens contém duplicatas",
            "objetivo": "Use print(len(tokens) != len(set(tokens))) para exibir True se houver repetição.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Como set() elimina repetidos, len(tokens) != len(set(tokens)) é True quando há duplicatas."]},
                {"titulo": "História e contexto", "paragrafos": ["Verifique se tokens = [\"T1\", \"T2\", \"T1\", \"T3\"] possui elementos repetidos."]},
                {"titulo": "Exemplo neutro", "exemplo": 'ids = ["a", "b", "a"]\nprint(len(ids) != len(set(ids)))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba len(tokens) != len(set(tokens)) usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Verificação de duplicatas concluída! Energia atual: {energia}.",
            "dicas": ["Escreva print(len(tokens) != len(set(tokens)))."],
        },
        {
            "titulo": "Calcular diferença len(tokens) - len(set(tokens))",
            "objetivo": "Use print(len(tokens) - len(set(tokens))) para exibir a diferença de tamanho.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Subtrair len(set(tokens)) de len(tokens) mostra quantos itens excedem o total de únicos."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule len(tokens) - len(set(tokens)) para tokens."]},
                {"titulo": "Exemplo neutro", "exemplo": 'ids = ["a", "b", "a"]\nprint(len(ids) - len(set(ids)))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba len(tokens) - len(set(tokens)) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Diferença entre total e únicos calculada! Energia atual: {energia}.",
            "dicas": ["Escreva print(len(tokens) - len(set(tokens)))."],
        },
    ],
}
