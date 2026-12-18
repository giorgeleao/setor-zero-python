# -*- coding: utf-8 -*-
"""Fase 275 — Verificar condições em registros com any() e all()."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "servicos": [
            {"nome": "auth", "lat": 20, "ok": True},
            {"nome": "fila", "lat": 95, "ok": True},
            {"nome": "cache", "lat": 15, "ok": True},
        ],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Verifique if any(s['lat'] >= 90 for s in servicos) e exiba True ou False com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "servicos": [
            {"nome": "auth", "lat": 20, "ok": True},
            {"nome": "fila", "lat": 95, "ok": True},
            {"nome": "cache", "lat": 15, "ok": True},
        ],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Verifique if all(s['ok'] for s in servicos) e exiba True ou False com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 275,
    "titulo": "Saúde dos Serviços",
    "conceito_logica": "Avaliar alertas e disponibilidade de registros com any() e all()",
    "boas_vindas_aria": "Fase 275: any() detecta gargalos isolados; all() confirma estabilidade geral.",
    "missoes": [
        {
            "titulo": "Detectar se algum serviço tem latência >= 90 com any()",
            "objetivo": "Use print(any(s[\"lat\"] >= 90 for s in servicos)) para exibir True ou False.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A expressão any(s[\"lat\"] >= 90 for s in servicos) retorna True se ao menos um serviço ultrapassar 90."]},
                {"titulo": "História e contexto", "paragrafos": ["Verifique se há algum gargalo em servicos com lat >= 90."]},
                {"titulo": "Exemplo neutro", "exemplo": 'ls = [{"t": 10}, {"t": 50}]\nprint(any(x["t"] >= 40 for x in ls))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba any(s[\"lat\"] >= 90 for s in servicos) usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Verificação de gargalo com any() concluída! Energia atual: {energia}.",
            "dicas": ["Escreva print(any(s[\"lat\"] >= 90 for s in servicos))."],
        },
        {
            "titulo": "Confirmar se todos os serviços têm ok == True com all()",
            "objetivo": "Use print(all(s[\"ok\"] for s in servicos)) para exibir True ou False.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A expressão all(s[\"ok\"] for s in servicos) retorna True apenas se todos os serviços estiverem saudáveis."]},
                {"titulo": "História e contexto", "paragrafos": ["Confira se todos os itens de servicos têm ok == True."]},
                {"titulo": "Exemplo neutro", "exemplo": 'ls = [{"ok": True}, {"ok": True}]\nprint(all(x["ok"] for x in ls))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba all(s[\"ok\"] for s in servicos) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Disponibilidade geral confirmada com all()! Energia atual: {energia}.",
            "dicas": ["Escreva print(all(s[\"ok\"] for s in servicos))."],
        },
    ],
}
