# -*- coding: utf-8 -*-
"""Sistema escalável de cidades, paletas e figurinhas por ciclo de 50 fases (1 a 500+)."""

PALETAS_CIDADES = [
    {
        "bg_primario": "#090d16",
        "bg_secundario": "#111827",
        "destaque": "#00f0ff",
        "destaque_secundario": "#f59e0b",
        "texto": "#e5e7eb",
        "borda": "#1f2937",
    },
    {
        "bg_primario": "#071312",
        "bg_secundario": "#0f2421",
        "destaque": "#10b981",
        "destaque_secundario": "#38bdf8",
        "texto": "#ecfdf5",
        "borda": "#134e4a",
    },
    {
        "bg_primario": "#12091d",
        "bg_secundario": "#1e1030",
        "destaque": "#c084fc",
        "destaque_secundario": "#fb7185",
        "texto": "#f5f3ff",
        "borda": "#3b0764",
    },
    {
        "bg_primario": "#171107",
        "bg_secundario": "#261c0b",
        "destaque": "#facc15",
        "destaque_secundario": "#fb923c",
        "texto": "#fefce8",
        "borda": "#713f12",
    },
    {
        "bg_primario": "#081221",
        "bg_secundario": "#0f213a",
        "destaque": "#60a5fa",
        "destaque_secundario": "#2dd4bf",
        "texto": "#eff6ff",
        "borda": "#1e3a8a",
    },
]

NOMES_CICLOS_500 = {
    1: ("Cidade 01 — Setor Zero", "Despertar da rede e fundamentos de lógica em Python."),
    2: ("Cidade 02 — Malha Conectada", "Expansão de rotas, coleções e novos padrões de lógica."),
    3: ("Cidade 03 — Núcleo Automatizado", "Automação de fluxos, validações e funções estruturadas."),
    4: ("Cidade 04 — Horizonte Solar", "Energia distribuída, simulações e regras compostas."),
    5: ("Cidade 05 — Porto de Dados", "Organização de registros, buscas, filtros e estatísticas."),
    6: ("Cidade 06 — Torre de Controle", "Coordenação de estados, decisões e rotinas modulares."),
    7: ("Cidade 07 — Distrito de Luz", "Integração de sistemas, métricas e resolução de casos."),
    8: ("Cidade 08 — Cidadela Digital", "Arquitetura lógica, padronização e automação de tarefas."),
    9: ("Cidade 09 — Fronteira Alta", "Desafios complexos de lógica, composição e análise."),
    10: ("Cidade 10 — Metrópole Setor Zero", "Consolidação das 500 fases e domínio amplo da lógica."),
}


def obter_ciclo_por_fase(numero_fase: int) -> dict:
    """Retorna a cidade/ciclo de 50 fases para qualquer fase (1 a 500+)."""
    fase_num = max(1, int(numero_fase))
    indice_ciclo = (fase_num - 1) // 50
    ciclo_num = indice_ciclo + 1
    fase_inicio = indice_ciclo * 50 + 1
    fase_fim = fase_inicio + 49

    if ciclo_num in NOMES_CICLOS_500:
        nome_cidade, descricao = NOMES_CICLOS_500[ciclo_num]
    else:
        nome_cidade = f"Cidade {ciclo_num:02d} — Expansão Além das 500"
        descricao = f"Etapa {ciclo_num} ({fase_inicio} a {fase_fim}) com nova identidade visual e figurinha própria."

    tema = PALETAS_CIDADES[indice_ciclo % len(PALETAS_CIDADES)]
    figurinha_id = f"cidade_{ciclo_num:02d}_finalizada"

    return {
        "ciclo": ciclo_num,
        "fase_inicio": fase_inicio,
        "fase_fim": fase_fim,
        "nome_cidade": nome_cidade,
        "figurinha_id": figurinha_id,
        "figurinha_titulo": f"{nome_cidade} (Finalizada)",
        "tema": tema,
        "descricao": descricao,
    }


def listar_ciclos_ate_fase(fase_maxima: int = 500) -> list[dict]:
    """Gera a lista de ciclos de 50 fases até o limite informado (padrão: 500)."""
    limite = max(50, int(fase_maxima))
    total_ciclos = (limite - 1) // 50 + 1
    return [obter_ciclo_por_fase(c * 50) for c in range(1, total_ciclos + 1)]


def atualizar_figurinhas_concluidas(progresso: dict, fases_concluidas: list[int]) -> list[str]:
    """Desbloqueia a figurinha da cidade apenas ao concluir todas as 50 fases do ciclo."""
    concluidas_set = {int(f) for f in fases_concluidas}
    figurinhas = list(progresso.get("figurinhas_cidades", []))

    max_fase = max([500] + list(concluidas_set))
    ultimo_ciclo = obter_ciclo_por_fase(max_fase)["ciclo"]

    for c_num in range(1, ultimo_ciclo + 1):
        ciclo_info = obter_ciclo_por_fase(c_num * 50)
        fases_do_ciclo = set(range(ciclo_info["fase_inicio"], ciclo_info["fase_fim"] + 1))
        if fases_do_ciclo.issubset(concluidas_set):
            fig_id = ciclo_info["figurinha_id"]
            if fig_id not in figurinhas:
                figurinhas.append(fig_id)

    progresso["figurinhas_cidades"] = figurinhas
    return figurinhas