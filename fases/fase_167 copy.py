# -*- coding: utf-8 -*-
"""Fase 167 — Avaliar coleções de condições com any() e all()."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "cargas": [60, 75, 80, 55]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Verifique se TODOS os valores em cargas são >= 50 com all(c >= 50 for c in cargas) e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "cargas": [60, 75, 80, 55]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Verifique se ALGUM valor em cargas é > 75 com any(c > 75 for c in cargas) e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 167,
    "titulo": "Todos e Algum",
    "conceito_logica": "Aplicar all() para exigência universal e any() para existência",
    "boas_vindas_aria": "Fase 167: all() exige que todos passem no teste; any() exige pelo menos um.",
    "missoes": [
        {
            "titulo": "Verificar se todos os itens de cargas são >= 50 com all()",
            "objetivo": "Use print(all(c >= 50 for c in cargas)) para testar o piso mínimo em todos os itens.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A função all() retorna True apenas quando todos os elementos satisfazem a condição."]},
                {"titulo": "História e contexto", "paragrafos": ["Confira se toda a lista cargas = [60, 75, 80, 55] está em ou acima de 50."]},
                {"titulo": "Exemplo neutro", "exemplo": "xs = [12, 18, 25]\nprint(all(n >= 10 for n in xs))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba all(c >= 50 for c in cargas) usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Teste universal com all() concluído! Energia atual: {energia}.",
            "dicas": ["Escreva print(all(c >= 50 for c in cargas))."],
        },
        {
            "titulo": "Verificar se algum item de cargas é > 75 com any()",
            "objetivo": "Use print(any(c > 75 for c in cargas)) para verificar se há valor acima de 75.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A função any() retorna True se pelo menos um elemento atender à condição."]},
                {"titulo": "História e contexto", "paragrafos": ["Verifique se existe algum valor maior que 75 em cargas."]},
                {"titulo": "Exemplo neutro", "exemplo": "xs = [12, 18, 25]\nprint(any(n > 20 for n in xs))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba any(c > 75 for c in cargas) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Teste de existência com any() concluído! Energia atual: {energia}.",
            "dicas": ["Escreva print(any(c > 75 for c in cargas))."],
        },
    ],
}
