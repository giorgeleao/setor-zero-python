# -*- coding: utf-8 -*-
"""Fase 296 — Montar resumos formatados a partir de dicionários em função."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "nodo": {"id": "N-06", "pts": 92},
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina resumir_nodo(n) retornando f\"{n['id']}: {n['pts']} pts\", chame e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "nodos": [{"id": "N-06", "pts": 92}, {"id": "N-07", "pts": 78}],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Una os resumos com ' | ' usando ' | '.join(resumir_nodo(n) for n in nodos) e print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 296,
    "titulo": "Resumo por Nodo",
    "conceito_logica": "Formatar campos de dicionário em f-strings dentro de função reutilizável",
    "boas_vindas_aria": "Fase 296: resumir_nodo() padroniza como cada nodo aparece nos relatórios.",
    "missoes": [
        {
            "titulo": "Criar resumir_nodo(n) retornando \"id: pts pts\"",
            "objetivo": "Defina resumir_nodo(n) retornando f\"{n['id']}: {n['pts']} pts\", chame com nodo e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Extrair n['id'] e n['pts'] dentro de uma f-string formata o resumo do nodo em uma linha."]},
                {"titulo": "História e contexto", "paragrafos": ["Formate nodo = {\"id\": \"N-06\", \"pts\": 92} usando função."]},
                {"titulo": "Exemplo neutro", "exemplo": 'def resumo(item):\n    return f"{item[\'cod\']}: {item[\'v\']} pts"\n\nprint(resumo({"cod": "A1", "v": 15}))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina resumir_nodo(n), chame com nodo e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Resumo do nodo formatado! Energia atual: {energia}.",
            "dicas": ["Retorne f\"{n['id']}: {n['pts']} pts\" e chame print(resumir_nodo(nodo))."],
        },
        {
            "titulo": "Unir resumos de nodos com ' | ' usando .join()",
            "objetivo": "Use print(\" | \".join(resumir_nodo(n) for n in nodos)) para exibir a linha.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Combinar .join() com resumir_nodo(n) monta uma faixa de status compacta para vários nodos."]},
                {"titulo": "História e contexto", "paragrafos": ["Junte os resumos de nodos separados por \" | \"."]},
                {"titulo": "Exemplo neutro", "exemplo": 'def resumo(item):\n    return f"{item[\'cod\']}: {item[\'v\']} pts"\n\nxs = [{"cod": "A1", "v": 15}, {"cod": "A2", "v": 20}]\nprint(" | ".join(resumo(x) for x in xs))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba \" | \".join(resumir_nodo(n) for n in nodos) com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Faixa de resumos exibida! Energia atual: {energia}.",
            "dicas": ["Escreva print(\" | \".join(resumir_nodo(n) for n in nodos))."],
        },
    ],
}
