# -*- coding: utf-8 -*-
"""Fase 7: Contagem e Repetição com for — Capítulo 7 da reconstrução."""
import ast


def _tem_for_range(arvore):
    for no in ast.walk(arvore):
        if isinstance(no, ast.For) and isinstance(no.iter, ast.Call):
            if isinstance(no.iter.func, ast.Name) and no.iter.func.id == "range":
                return True
    return False


def _verificar_m1(arvore, saida, env, ini):
    if not _tem_for_range(arvore):
        return "Use um laço 'for' com 'range(...)' para repetir a verificação das torres."
    linhas = [linha.strip() for linha in saida.splitlines() if linha.strip()]
    if len(linhas) < 3:
        return "Faça o laço exibir pelo menos 3 linhas na saída para confirmar a varredura."
    return None


def _verificar_m2(arvore, saida, env, ini):
    if not _tem_for_range(arvore):
        return "Use um laço 'for' com 'range(...)' para percorrer os blocos numerados."
    if "soma" not in env or isinstance(env["soma"], bool) or not isinstance(env["soma"], (int, float)):
        return "Crie e atualize a variável numérica 'soma' dentro do laço for."
    if env["soma"] <= 0:
        return "Some os valores dentro do laço for para que 'soma' acumule um resultado maior que zero."
    if not saida.strip():
        return "Exiba o valor acumulado usando print(soma) ao final do código."
    return None


FASE = {
    "numero": 7,
    "titulo": "Contagem e Repetição com for",
    "boas_vindas_aria": (
        "Capítulo 7 — Ronda pelas Torres: Checar cada antena ou quarteirão um por "
        "um na mão cansaria qualquer operador. Vamos usar laços 'for' e 'range()' "
        "para automatizar a varredura da cidade!"
    ),
    "regras_ast": [
        ["for ... in range(...)", "Obrigatório usar laço for com range()."],
        ["Indentação do bloco", "Tudo o que repete a cada volta fica indentado sob o for."],
        ["Variável acumuladora", "Na segunda missão, use soma para acumular valores."],
    ],
    "missoes": [
        {
            "titulo": "Varredura de Torres",
            "objetivo": "Use 'for' com 'range(3)' (ou maior) para exibir mensagens de checagem das torres.",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 45,
            "sucesso": (
                "Varredura concluída com sucesso! As torres de comunicação responderam "
                "em fila sem precisar repetir o código na mão. Energia atual: {energia}."
            ),
            "dicas": [
                "Escreva for passo in range(3): e indente um print(...) na linha de baixo.",
                "Você pode usar f-strings ou texto livre dentro do print que fica dentro do for.",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 1: Testando os Repetidores de Sinal",
                    "paragrafos": [
                        "Três repetidores precisam ser testados em sequência para ampliar o alcance do rádio no Setor Zero.",
                        "ARIA sorri: 'Em vez de copiar o mesmo print várias vezes, um for com range() faz o serviço limpo e rápido.'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'for ciclo in range(3):\n    print(f"Verificando nó {ciclo}")',
                },
            ],
        },
        {
            "titulo": "Acumulador de Carga",
            "objetivo": "Use 'for' e 'range(...)' para somar valores em 'soma' e exiba 'soma' com print.",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 50,
            "sucesso": (
                "Carga acumulada e validada! A subestação registrou o total somado "
                "pelo laço automático. Energia atual: {energia}."
            ),
            "dicas": [
                "Comece com soma = 0 antes do laço for.",
                "Dentro do for, faça soma += ... (ou soma = soma + ...) e fora do laço use print(soma).",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 2: Somando Lotes de Energia",
                    "paragrafos": [
                        "Cada rodada de medição entrega um lote de energia para a subestação local. Precisamos somar tudo na variável soma.",
                        "ARIA lembra: 'Lembre-se de criar soma = 0 antes do for e imprimir soma depois que o laço terminar.'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": "total_lotes = 0\nfor i in range(1, 4):\n    total_lotes += i * 10\nprint(total_lotes)",
                },
            ],
        },
    ],
}