# -*- coding: utf-8 -*-
"""Fase 500 — Encerramento do Setor Zero: consolidação das 500 fases."""

import ast


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "cidades": [
            {"id": "C01", "pts": 100, "ok": True},
            {"id": "C05", "pts": 95, "ok": True},
            {"id": "C10", "pts": 100, "ok": True},
        ],
    }


def _ver_m1(arvore, saida, env, ini):
    esperado = sum(c["pts"] for c in ini["cidades"] if c["ok"])
    if saida.strip() != str(esperado):
        return f"Exiba a soma dos 'pts' aprovados ({esperado}) com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 15


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "cidades": [
            {"id": "C01", "pts": 100, "ok": True},
            {"id": "C05", "pts": 95, "ok": True},
            {"id": "C10", "pts": 100, "ok": True},
        ],
    }


def _ver_m2(arvore, saida, env, ini):
    ordenada = sorted(ini["cidades"], key=lambda c: c["pts"], reverse=True)
    esperado = str([c["id"] for c in ordenada])
    if saida.strip() != esperado:
        return "Ordene as cidades por 'pts' decrescente e exiba a lista de 'id' com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 15


def _inicial_m3(ctx):
    return {"energia": ctx.get("energia", 0), "fases_concluidas": 500, "meta_fases": 500}


def _ver_m3(arvore, saida, env, ini):
    tem_funcao = any(isinstance(no, ast.FunctionDef) for no in ast.walk(arvore))
    if not tem_funcao:
        return "Defina uma função (def ...) para validar fases_concluidas >= meta_fases."
    if saida.strip() != "True":
        return "Chame a função com fases_concluidas e meta_fases e exiba True com print()."
    return None


def _ef_m3(env, ini, saida):
    return int(ini.get("energia", 0)) + 20


def _inicial_m4(ctx):
    return {"energia": ctx.get("energia", 0), "projeto": "SETOR_ZERO", "versao": "500"}


def _ver_m4(arvore, saida, env, ini):
    esperado = f'{ini["projeto"]}:{ini["versao"]}:OK'
    if saida.strip() != esperado:
        return f"Exiba a assinatura {esperado} usando f-string e print()."
    return None


def _ef_m4(env, ini, saida):
    return int(ini.get("energia", 0)) + 30


FASE = {
    "numero": 500,
    "titulo": "Núcleo Setor Zero",
    "conceito_logica": "Consolidar agregação, ordenação, função de validação e assinatura final das 500 fases",
    "boas_vindas_aria": "Fase 500: o Núcleo do Setor Zero aguarda sua assinatura final. Parabéns pela jornada!",
    "missoes": [
        {
            "titulo": "Somar 'pts' das cidades aprovadas (ok == True)",
            "objetivo": "Use print(sum(c[\"pts\"] for c in cidades if c[\"ok\"])) para exibir o total.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Somar c[\"pts\"] para c[\"ok\"] consolida o score das cidades validadas."]},
                {"titulo": "História e contexto", "paragrafos": ["Some \"pts\" das cidades com ok == True em cidades."]},
                {"titulo": "Exemplo neutro", "exemplo": 'recs = [{"v": 35, "ok": True}, {"v": 15, "ok": False}]\nprint(sum(r["v"] for r in recs if r["ok"]))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sum(c[\"pts\"] for c in cidades if c[\"ok\"]) com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Pontuação consolidada! Energia atual: {energia}.",
            "dicas": ["Some apenas os dicionários em que c[\"ok\"] é verdadeiro."],
        },
        {
            "titulo": "Ordenar cidades por 'pts' decrescente e exibir os 'id'",
            "objetivo": "Ordene com sorted(cidades, key=lambda c: c[\"pts\"], reverse=True) e exiba os 'id' com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Ordenar por chave numérica decrescente destaca os maiores desempenhos."]},
                {"titulo": "História e contexto", "paragrafos": ["Mostre os \"id\" de cidades em ordem decrescente de \"pts\"."]},
                {"titulo": "Exemplo neutro", "exemplo": 'recs = [{"id": "U", "v": 10}, {"id": "V", "v": 40}]\nord = sorted(recs, key=lambda r: r["v"], reverse=True)\nprint([r["id"] for r in ord])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Ordene cidades por \"pts\" (reverse=True) e imprima os \"id\" com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Ranking final exibido! Energia atual: {energia}.",
            "dicas": ["Use reverse=True em sorted() com key baseada em c[\"pts\"]."],
        },
        {
            "titulo": "Confirmar conclusão das 500 fases com função",
            "objetivo": "Defina uma função que compare fases_concluidas >= meta_fases e exiba o resultado com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Encapsular a validação final em uma função fecha o ciclo com clareza."]},
                {"titulo": "História e contexto", "paragrafos": ["Com fases_concluidas = 500 e meta_fases = 500, confirme o encerramento."]},
                {"titulo": "Exemplo neutro", "exemplo": "def atingiu(atual, alvo):\n    return atual >= alvo\n\nprint(atingiu(95, 80))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina a função, chame com fases_concluidas e meta_fases e exiba com print()."]},
            ],
            "inicial": _inicial_m3,
            "verificar": _ver_m3,
            "energia_final": _ef_m3,
            "sucesso": "500 fases confirmadas! Energia atual: {energia}.",
            "dicas": ["Crie uma função com def que retorne a comparação >= entre os dois valores."],
        },
        {
            "titulo": "Emitir a assinatura final do Setor Zero",
            "objetivo": "Use print(f\"{projeto}:{versao}:OK\") para selar a conclusão.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Formatar uma assinatura padronizada registra o fechamento oficial do projeto."]},
                {"titulo": "História e contexto", "paragrafos": ["Emita a assinatura final usando projeto, versao e ':OK'."]},
                {"titulo": "Exemplo neutro", "exemplo": 'a, b = "MOD", "1"\nprint(f"{a}:{b}:OK")'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba f\"{projeto}:{versao}:OK\" usando print()."]},
            ],
            "inicial": _inicial_m4,
            "verificar": _ver_m4,
            "energia_final": _ef_m4,
            "sucesso": "SETOR ZERO CONCLUÍDO! Energia final: {energia}.",
            "dicas": ["Combine projeto, versao e :OK dentro de uma f-string."],
        },
    ],
}
