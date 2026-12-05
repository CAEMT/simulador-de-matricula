                    marcar_periodo(grade_versao, MATRIZ_ATUAL, periodo, False)
                    st.rerun()

            for codigo, dados in materias.items():
                st.checkbox(
                    f"**{codigo}** - {dados['nome']}",
                    key=chave_checkbox(grade_versao, codigo),
                )


# ============================================================
# CÁLCULOS DO ESTADO ATUAL
# ============================================================

concluidas = disciplinas_concluidas(grade_versao, DISCIPLINAS)
total_materias = len(DISCIPLINAS)
total_concluidas = len(concluidas)
progresso = round((total_concluidas / total_materias) * 100) if total_materias else 0

liberadas = []
bloqueadas = []
pendentes_validacao = []

for codigo, dados in DISCIPLINAS.items():
    if codigo in concluidas:
        continue

    requisitos = dados.get("req")
    if requisitos is None:
        pendentes_validacao.append((codigo, dados))
        continue

    faltantes = [req for req in requisitos if req not in concluidas]
    if faltantes:
        bloqueadas.append((codigo, dados, faltantes))
    else:
        # Correquisitos não impedem a liberação quando podem ser cursados
        # simultaneamente; são apresentados como orientação ao estudante.
        corequisitos_pendentes = [
            item for item in dados.get("coreq", []) if item not in concluidas
        ]
        liberadas.append((codigo, dados, corequisitos_pendentes))


# ============================================================
# BARRA DE STATUS
# ============================================================

st.markdown(
    '<div class="status-bar">'
    '<div class="status-item">'
    '<div class="status-label">Concluídas</div>'
    f'<div class="status-value">{total_concluidas}</div>'
    '</div>'
    '<div class="status-divider"></div>'
    '<div class="status-item">'
    '<div class="status-label">Total da grade</div>'
    f'<div class="status-value">{total_materias}</div>'
    '</div>'
    '<div class="status-divider"></div>'
    '<div class="status-item">'
    '<div class="status-label">Progresso</div>'
    f'<div class="status-value">{progresso}%</div>'
    '</div>'
    '</div>',
    unsafe_allow_html=True,
)


# ============================================================
# COLUNA DIREITA - RESULTADOS
# ============================================================

with col_direita:
    st.markdown("### 2. Disciplinas disponíveis pelo histórico")
    st.caption(f"Grade {grade_versao} · Análise baseada nas disciplinas marcadas como concluídas.")

    if liberadas:
        st.markdown(
            '<div class="divisoria">DISCIPLINAS COM PRÉ-REQUISITOS ATENDIDOS</div>',
            unsafe_allow_html=True,
        )
        for codigo, dados, corequisitos_pendentes in liberadas:
            renderizar_disponivel(codigo, dados, corequisitos_pendentes)
    else:
        st.info("Nenhuma disciplina com pré-requisitos confirmados foi liberada neste momento.")

    if bloqueadas:
        with st.expander(f"Ver disciplinas bloqueadas por pré-requisitos ({len(bloqueadas)})"):
            for codigo, dados, faltantes in bloqueadas:
                renderizar_bloqueada(codigo, dados, faltantes)

    if pendentes_validacao:
        with st.expander(f"Ver disciplinas com pré-requisitos pendentes de validação ({len(pendentes_validacao)})"):
            for codigo, dados in pendentes_validacao:
                renderizar_pendente(codigo, dados)


# ============================================================
# RODAPÉ
# ============================================================

st.markdown("---")
st.caption(
    "Ferramenta independente e não oficial. A disponibilidade real de turmas, "
    "regras acadêmicas e pré-requisitos, correquisitos, códigos e eventuais alterações curriculares devem ser conferidos no SIGAA/UNIFEI."
)
