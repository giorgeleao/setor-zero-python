# -*- coding: utf-8 -*-
"""Fase 349 — Pré-portal da Cidade 07: consolidar ordenação e validação final."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "modulos": [
            {"id": "M1", "ok": True},
            {"id": "M2", "ok": True},
            {"id": "M3", "ok": True},
        ],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina modulos_ok(ms) retornando all(m['ok'] for m in ms), chame e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "modulos": [
            {"id": "M1", "ok": True},
            {"id": "M2", "ok": True},
            {"id": "M3", "ok": True},
        ],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba sorted(m['id'] for m in modulos if m['ok']) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 349,
    "titulo": "Pré-Portal 07",
    "conceito_logica": "Validar prontidão com all() e listar módulos aprovados ordenados",
    "boas_vindas_aria": "Fase 349: última etapa antes do portal da Cidade 07! Verifique os módulos.",
    "missoes": [
        {
            "titulo": "Criar modulos_ok(ms) usando all(m['ok'] for m in ms)",
            "objetivo": "Defina modulos_ok(ms) retornando all(m[\"ok\"] for m in ms), chame com modulos e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Encapsular all(m[\"ok\"] for m in ms) confirma que todos os módulos da Cidade 07 passaram."]},
                {"titulo": "História e contexto", "paragrafos": ["Verifique se todos os módulos em modulos estão aprovados."]},
                {"titulo": "Exemplo neutro", "exemplo": 'def ok_todos(ls):\n    return all(x["ok"] for x in ls)\n\nprint(ok_todos([{"ok": True}, {"ok": True}]))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina modulos_ok(ms), chame com modulos e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Módulos validados com sucesso! Energia atual: {energia}.",
            "dicas": ["Retorne all(m[\"ok\"] for m in ms) e chame print(modulos_ok(modulos))."],
        },
        {
            "titulo": "Listar IDs ordenados dos módulos aprovados",
            "objetivo": "Use print(sorted(m[\"id\"] for m in modulos if m[\"ok\"])) para exibir os IDs.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Combinar sorted() com o filtro m[\"ok\"] gera a lista ordenada de módulos prontos."]},
                {"titulo": "História e contexto", "paragrafos": ["Liste os IDs aprovados de modulos em ordem crescente."]},
                {"titulo": "Exemplo neutro", "exemplo": 'ls = [{"id": "B", "ok": True}, {"id": "A", "ok": True}]\nprint(sorted(x["id"] for x in ls if x["ok"]))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sorted(m[\"id\"] for m in modulos if m[\"ok\"]) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "IDs dos módulos aprovados exibidos! Energia atual: {energia}.",
            "dicas": ["Escreva print(sorted(m[\"id\"] for m in modulos if m[\"ok\"]))."],
        },
    ],
}
