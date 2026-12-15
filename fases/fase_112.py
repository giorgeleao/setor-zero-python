# -*- coding: utf-8 -*-
"""Fase 112 — Avaliar coleções inteiras com any() e all()."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "cargas": [40, 55, 120, 35]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Use any(c > 100 for c in cargas) (ou similar) e exiba o resultado com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "cargas": [40, 55, 120, 35]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Use all(c > 0 for c in cargas) (ou similar) e exiba o resultado com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 112,
    "titulo": "Sentinela Coletivo",
    "conceito_logica": "Verificar se algum (any) ou todos (all) os itens atendem a uma condição",
    "boas_vindas_aria": "Fase 112: any() retorna True se ao menos um item passar; all() exige que todos passem.",
    "missoes": [
        {
            "titulo": "Detectar se alguma carga passa de 100 com any()",
            "objetivo": "Use print(any(c > 100 for c in cargas)) para testar se existe pico acima de 100.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A função any(condicao for x in seq) devolve True assim que encontra pelo menos um item verdadeiro."]},
                {"titulo": "História e contexto", "paragrafos": ["A lista cargas tem [40, 55, 120, 35]. Confira se algum valor ultrapassa 100."]},
                {"titulo": "Exemplo neutro", "exemplo": "vals = [10, 20, 5]\nprint(any(v > 15 for v in vals))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Use any() para verificar se alguma carga é > 100 e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Verificação com any() concluída! Energia atual: {energia}.",
            "dicas": ["Escreva print(any(c > 100 for c in cargas))."],
        },
        {
            "titulo": "Confirmar se todas as cargas são positivas com all()",
            "objetivo": "Use print(all(c > 0 for c in cargas)) para confirmar que todos os valores são maiores que 0.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A função all(condicao for x in seq) retorna True somente se todos os elementos satisfizerem a condição."]},
                {"titulo": "História e contexto", "paragrafos": ["Verifique se todas as leituras de cargas estão acima de zero."]},
                {"titulo": "Exemplo neutro", "exemplo": "vals = [10, 20, 5]\nprint(all(v > 0 for v in vals))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Use all() para conferir se todas as cargas são > 0 e imprima com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Verificação com all() concluída! Energia atual: {energia}.",
            "dicas": ["Escreva print(all(c > 0 for c in cargas))."],
        },
    ],
}