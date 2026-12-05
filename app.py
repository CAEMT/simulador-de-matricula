import html

import streamlit as st


# ============================================================
# CONFIGURAÇÃO DA PÁGINA
# ============================================================

st.set_page_config(
    page_title="Fluxograma Inteligente - Engenharia de Materiais UNIFEI",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="collapsed",
)


# ============================================================
# ESTILO - SOMENTE MODO CLARO
# ============================================================

st.markdown(
    """
<style>
:root {
    --caemt-color: #4A148C;
    --unifei-color: #0056B3;
    --background-color: #FFFFFF;
    --secondary-background: #F7F9FC;
    --text-color: #1F2937;
    --muted-color: #5F6B7A;
    --border-color: #D8DEE8;

    --suggestion-bg: #EAF7EE;
    --suggestion-border: #18864B;
    --suggestion-text: #126836;

    --blocked-bg: #FDECEC;
    --blocked-border: #C93434;
    --blocked-text: #A32121;

    --neutral-bg: #F7F9FC;
    --neutral-border: #D8DEE8;
    --neutral-text: #475467;
}

html,
body,
[data-testid="stAppViewContainer"],
[data-testid="stMain"] {
    color-scheme: light !important;
}

[data-testid="stAppViewContainer"],
[data-testid="stMain"],
[data-testid="stMainBlockContainer"] {
    background-color: var(--background-color) !important;
    color: var(--text-color) !important;
}

[data-testid="stHeader"] {
    background-color: rgba(255, 255, 255, 0.96) !important;
}

#MainMenu,
footer {
    visibility: hidden;
}


/* ==========================================================
   CORREÇÃO MÍNIMA DOS WIDGETS NATIVOS DO STREAMLIT
   Mantém toda a lógica e as duas grades inalteradas.
   ========================================================== */

/* Reforça as variáveis de tema usadas pelo Streamlit. */
:root,
[data-testid="stAppViewContainer"] {
    --st-primary-color: #4A148C !important;
    --st-background-color: #FFFFFF !important;
    --st-secondary-background-color: #F7F9FC !important;
    --st-text-color: #1F2937 !important;
    color-scheme: light !important;
}

/* SELECTBOX: caixa fechada */
[data-testid="stSelectbox"] div[data-baseweb="select"] > div {
    background-color: #FFFFFF !important;
    color: #1F2937 !important;
    border: 1px solid #D8DEE8 !important;
    box-shadow: none !important;
}

[data-testid="stSelectbox"] div[data-baseweb="select"] > div:hover,
[data-testid="stSelectbox"] div[data-baseweb="select"] > div:focus-within {
    background-color: #FFFFFF !important;
    border-color: #98A2B3 !important;
}

[data-testid="stSelectbox"] div[data-baseweb="select"] span,
[data-testid="stSelectbox"] div[data-baseweb="select"] div,
[data-testid="stSelectbox"] div[data-baseweb="select"] p {
    color: #1F2937 !important;
}

[data-testid="stSelectbox"] div[data-baseweb="select"] svg {
    color: #1F2937 !important;
    fill: #1F2937 !important;
}

/* SELECTBOX: menu aberto */
div[data-baseweb="popover"],
div[data-baseweb="menu"],
ul[role="listbox"] {
    background-color: #FFFFFF !important;
    color: #1F2937 !important;
}

li[role="option"] {
    background-color: #FFFFFF !important;
    color: #1F2937 !important;
}

li[role="option"]:hover,
li[role="option"][aria-selected="true"] {
    background-color: #F1F4F8 !important;
    color: #1F2937 !important;
}

/* BOTÕES */
[data-testid="stButton"] button {
    background-color: #FFFFFF !important;
    color: #1F2937 !important;
    border: 1px solid #D8DEE8 !important;
    box-shadow: none !important;
}

[data-testid="stButton"] button:hover {
    background-color: #F7F9FC !important;
    color: #4A148C !important;
    border-color: #4A148C !important;
}

[data-testid="stButton"] button:disabled {
    background-color: #F7F9FC !important;
    color: #98A2B3 !important;
    border-color: #D8DEE8 !important;
    opacity: 1 !important;
}

/* CHECKBOXES: cobre as estruturas usadas por versões diferentes do Streamlit/BaseWeb. */
[data-testid="stCheckbox"] [role="checkbox"],
[data-testid="stCheckbox"] label[data-baseweb="checkbox"] > span:first-child,
[data-testid="stCheckbox"] label[data-baseweb="checkbox"] > div:first-child {
    background-color: #FFFFFF !important;
    border-color: #98A2B3 !important;
    color: #FFFFFF !important;
}

[data-testid="stCheckbox"] [role="checkbox"][aria-checked="true"],
[data-testid="stCheckbox"] label[data-baseweb="checkbox"]:has(input:checked) > span:first-child,
[data-testid="stCheckbox"] label[data-baseweb="checkbox"]:has(input:checked) > div:first-child {
    background-color: #4A148C !important;
    border-color: #4A148C !important;
}

[data-testid="stCheckbox"] input[type="checkbox"] {
    accent-color: #4A148C !important;
}

[data-testid="stCheckbox"] label,
[data-testid="stCheckbox"] label span,
[data-testid="stCheckbox"] label p {
    color: #1F2937 !important;
}

/* Campos BaseWeb genéricos, caso o Streamlit altere a implementação interna. */
[data-baseweb="input"] > div,
[data-baseweb="textarea"] > div {
    background-color: #FFFFFF !important;
    color: #1F2937 !important;
    border-color: #D8DEE8 !important;
}

input,
textarea {
    color-scheme: light !important;
}

.brand-container {
    display: flex;
    justify-content: space-between;
    align-items: center;
    font-size: 1.05rem;
    font-weight: 800;
    margin-bottom: -8px;
}

.brand-caemt {
    color: var(--caemt-color) !important;
}

.brand-unifei {
    color: var(--unifei-color) !important;
}

h1 {
    text-align: center;
    color: var(--text-color) !important;
    font-weight: 800;
    margin-top: 10px;
}

h2,
h3 {
    color: var(--text-color) !important;
}

.subtitle {
    text-align: center;
    color: var(--muted-color) !important;
    margin-top: -8px;
    margin-bottom: 22px;
}

.semester-badge-container {
    display: flex;
    justify-content: flex-end;
    align-items: center;
    width: 100%;
    padding-top: 29px;
}

.semester-badge {
    width: fit-content;
    margin: 0;
    padding: 7px 12px;
    border-radius: 999px;
    background: #EEF4FF;
    border: 1px solid #C9DBF5;
    color: var(--unifei-color) !important;
    font-size: 0.84rem;
    font-weight: 700;
    white-space: nowrap;
}

[data-testid="stWidgetLabel"] p,
[data-testid="stCheckbox"] p {
    color: var(--text-color) !important;
}

[data-testid="stExpander"] {
    background-color: #FFFFFF !important;
    border: 1px solid var(--border-color) !important;
    border-radius: 9px !important;
    overflow: hidden;
}

[data-testid="stExpander"] summary {
    background-color: var(--secondary-background) !important;
}

[data-testid="stExpander"] summary:hover {
    background-color: #EEF2F7 !important;
}

[data-testid="stExpander"] summary p {
    color: var(--text-color) !important;
    font-weight: 700;
}

hr {
    border-color: var(--border-color) !important;
    opacity: 0.8;
}

.status-bar {
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 28px;
    padding: 18px 24px;
    margin: 22px 0 26px 0;
    background: var(--secondary-background);
    border: 1px solid var(--border-color);
    border-radius: 10px;
}

.status-item {
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 5px;
    min-width: 125px;
}

.status-label {
    color: var(--muted-color) !important;
    font-size: 0.70rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.5px;
    text-align: center;
}

.status-value {
    color: var(--unifei-color) !important;
    font-size: 1.72rem;
    font-weight: 800;
    line-height: 1;
}

.status-divider {
    width: 1px;
    height: 42px;
    background-color: var(--border-color);
}

.sugestao-item,
.pendente-validacao,
.bloqueada-requisito {
    padding: 12px 15px;
    margin-bottom: 9px;
    border-radius: 7px;
    font-size: 0.94rem;
    line-height: 1.45;
}

.sugestao-item {
    background-color: var(--suggestion-bg);
    border: 1px solid #CAE9D5;
    border-left: 4px solid var(--suggestion-border);
    color: var(--suggestion-text) !important;
}

.sugestao-item strong {
    color: var(--suggestion-text) !important;
}

.pendente-validacao {
    background-color: var(--blocked-bg);
    border: 1px solid #F4CDCD;
    border-left: 4px solid var(--blocked-border);
    color: var(--blocked-text) !important;
}

.pendente-validacao strong,
.pendente-validacao span {
    color: var(--blocked-text) !important;
}

.bloqueada-requisito {
    background-color: var(--neutral-bg);
    border: 1px solid var(--neutral-border);
    border-left: 4px solid #98A2B3;
    color: var(--neutral-text) !important;
}

.bloqueada-requisito strong,
.bloqueada-requisito span {
    color: var(--neutral-text) !important;
}

.aviso-validacao,
.aviso-requisito {
    display: block;
    margin-top: 4px;
    font-size: 0.80rem;
    font-weight: 600;
}

.divisoria {
    margin: 24px 0 13px 0;
    padding-bottom: 7px;
    border-bottom: 1px solid var(--border-color);
    color: var(--muted-color) !important;
    font-size: 0.76rem;
    font-weight: 800;
    letter-spacing: 0.35px;
}

.small-note {
    color: var(--muted-color) !important;
    font-size: 0.82rem;
}

@media (max-width: 768px) {
    .brand-container {
        font-size: 0.92rem;
    }

    h1 {
        font-size: 1.9rem !important;
    }

    .subtitle {
        font-size: 0.91rem;
    }

    .status-bar {
        gap: 8px;
        padding: 14px 6px;
    }

    .status-item {
        min-width: 0;
        flex: 1;
    }

    .status-label {
        font-size: 0.57rem;
    }

    .status-value {
        font-size: 1.30rem;
    }

    .status-divider {
        height: 34px;
    }

    .semester-badge-container {
        justify-content: flex-start;
        padding-top: 0;
        margin-bottom: 10px;
    }

    .semester-badge {
        white-space: normal;
    }
}
</style>
""",
    unsafe_allow_html=True,
)


# ============================================================
# MATRIZES CURRICULARES
# ============================================================
#
# "req" contém os componentes que precisam estar concluídos
# para a disciplina aparecer como liberada no simulador.
# ============================================================

MATRIZ_2023 = {
    "1º Período": {
        "EMT101": {"nome": "Introdução à Engenharia de Materiais", "req": []},
        "CCO016": {"nome": "Fundamentos de Programação", "req": []},
        "IEPG21": {"nome": "Ciências Humanas e Sociais", "req": []},
        "MAT00A": {"nome": "Cálculo A", "req": []},
        "LET013": {"nome": "Escrita Acadêmica Científica", "req": []},
        "EMT102": {"nome": "Química Geral", "req": []},
        "DES005": {"nome": "Desenho Técnico Básico", "req": []},
    },
    "2º Período": {
        "EMT037T": {"nome": "Ciência dos Materiais I - Teórica", "req": ["EMT102", "LET013"]},
        "EMT037P": {"nome": "Ciência dos Materiais I - Experimental", "req": ["EMT102", "LET013"]},
        "FIS210": {"nome": "Física I", "req": ["MAT00A"]},
        "FIS212": {"nome": "Física Experimental I", "req": ["MAT00A"]},
        "MAT00B": {"nome": "Cálculo B", "req": ["MAT00A"]},
        "MAT00D": {"nome": "Equações Diferenciais A", "req": ["MAT00A"]},
        "QUI212": {"nome": "Química Geral Experimental", "req": ["EMT102"]},
        "EMT201": {"nome": "Química Inorgânica", "req": ["EMT102"]},
        "DES006": {"nome": "Desenho Técnico Auxiliado por Computador", "req": ["DES005"]},
    },
    "3º Período": {
        "EMT038": {"nome": "Ciência dos Materiais II", "req": ["EMT037T", "EMT037P"]},
        "FIS310": {"nome": "Física II A", "req": ["FIS210"]},
        "FIS320": {"nome": "Física II B", "req": ["FIS210"]},
        "EME303": {"nome": "Estática", "req": ["MAT00B"]},
        "MAT00C": {"nome": "Cálculo C", "req": ["MAT00B"]},
        "MAT00N": {"nome": "Cálculo Numérico", "req": ["MAT00A"]},
        "EMT103": {"nome": "Físico-Química", "req": ["EMT102", "MAT00A"]},
        "QUI022": {"nome": "Química Orgânica", "req": ["EMT102"]},
    },
    "4º Período": {
        "EMT039": {"nome": "Termodinâmica", "req": ["EMT037T", "EMT037P", "EMT103"]},
        "FIS410": {"nome": "Física III", "req": ["FIS210"]},
        "EME405T": {"nome": "Resistência dos Materiais", "req": ["EME303"]},
        "IEM405P": {"nome": "Resistência dos Materiais - Experimental", "req": ["EME303"]},
        "MAT013": {"nome": "Probabilidade e Estatística", "req": ["MAT00A"]},
        "MAT00E": {"nome": "Equações Diferenciais B", "req": ["MAT00D", "MAT00N"]},
        "EMT070": {"nome": "Materiais e Ambiente", "req": []},
        "QUI105": {"nome": "Química Analítica", "req": ["QUI102"]},
        "QUI115": {"nome": "Química Analítica Experimental", "req": ["EMT102", "QUI022"]},
    },
    "5º Período": {
        "EMT502T": {"nome": "Materiais Cerâmicos", "req": ["EMT038"]},
        "EMT502P": {"nome": "Materiais Cerâmicos - Experimental", "req": ["EMT038"]},
        "EMT501": {"nome": "Metalurgia Física", "req": ["EMT038"]},
        "EMT072": {"nome": "Produção de Ligas", "req": ["EMT037T"]},
        "FIS510": {"nome": "Física IV A", "req": ["FIS410"]},
        "IEM002T": {"nome": "Fenômenos de Transporte II", "req": ["FIS320"]},
        "IEM002P": {"nome": "Fenômenos de Transporte II - Experimental", "req": ["FIS320"]},
        "EME505T": {"nome": "Resistência dos Materiais II", "req": ["EME405T", "IEM405P"]},
        "IEM505P": {"nome": "Resistência dos Materiais II - Experimental", "req": ["EME405T", "IEM405P"]},
        "EMT503": {"nome": "Introdução aos Polímeros", "req": ["QUI212", "QUI022"]},
    },
    "6º Período": {
        "EMT049T": {"nome": "Conformação de Metais e Cerâmicas", "req": ["EMT502T"]},
        "EMT049P": {"nome": "Conformação de Metais e Cerâmicas - Experimental", "req": ["EMT502T"]},
        "EMT069": {"nome": "Diagrama de Fases", "req": ["EMT501"]},
        "EMT071": {"nome": "Processos de Fabricação I", "req": ["EMT501"]},
        "EMT071P": {"nome": "Processos de Fabricação I - Experimental", "req": ["EMT501"]},
        "EMT601T": {"nome": "Comportamento Mecânico dos Materiais", "req": ["EME505T"]},
        "EME605T": {"nome": "Transferência de Calor I", "req": []},
        "EME605P": {"nome": "Transferência de Calor I - Experimental", "req": []},
        "EEB100": {"nome": "Eletricidade Básica", "req": []},
        "EMT047T": {"nome": "Estrutura e Propriedades dos Polímeros", "req": ["MAT00N", "QUI115", "EMT503"]},
        "EMT063": {"nome": "Reologia", "req": ["EMT503"]},
    },
    "7º Período": {
        "EMT024T": {"nome": "Processamento de Materiais Cerâmicos", "req": ["EMT505T"]},
        "EMT024P": {"nome": "Processamento de Materiais Cerâmicos - Experimental", "req": ["EMT505T"]},
        "EMT025T": {"nome": "Técnicas de Caracterização de Materiais", "req": ["EMT037T"]},
        "EMT125P": {"nome": "Técnicas de Caracterização de Materiais - Experimental", "req": ["EMT037T"]},
        "EMT030": {"nome": "Fundamentos de Oxidação e Corrosão de Metais", "req": ["EMT103", "EMT038"]},
        "EMT066T": {"nome": "Tratamento Térmico", "req": ["EMT037T",  "EMT069"]},
        "EMT066P": {"nome": "Tratamento Térmico - Experimental", "req": ["EMT037T", "EMT069"]},
        "EMT147P": {"nome": "Estrutura e Propriedades dos Polímeros - Experimental", "req": ["QUI212", "MAT00N", "EMT047T", "EMT503"]},
        "EMT045T": {"nome": "Síntese de Polímeros", "req": ["QUI022", "EMT503"]},
        "EMT701": {"nome": "Materiais Compósitos", "req": ["EMT503"]},
    },
    "8º Período": {
        "EMT027T": {"nome": "Vidros e Vitrocerâmicos", "req": ["EMT502"]},
        "EMT046": {"nome": "Processamento Aplicado de Materiais Cerâmicos", "req": ["EMT502"]},
        "EMT067": {"nome": "Seleção de Materiais", "req": ["EMT025T", "EMT072"]},
        "EMT065T": {"nome": "Processos de Fabricação II", "req": ["EMT071"]},
        "EMT022T": {"nome": "Tratamento Superficial de Metais", "req": ["EMT030"]},
        "EP7006": {"nome": "Higiene e Segurança do Trabalho", "req": []},
        "EMT045P": {"nome": "Síntese de Polímeros - Experimental", "req": ["EMT503", "EMT045T"]},
        "EMT042T": {"nome": "Processamento de Polímeros", "req": ["DES006", "EMT047T", "EMT063"]},
        "EMT142P": {"nome": "Processamento de Polímeros - Experimental", "req": ["DES006", "EMT047T", "EMT063"]},
        "EMT801P": {"nome": "Processamento de Compósitos - Experimental", "req": ["EMT701"]},
    },
    "9º Período": {
        "IEPG22": {"nome": "Administração Aplicada", "req": []},
        "IEPG10": {"nome": "Engenharia Econômica", "req": []},
        "EMT068": {"nome": "Aditivos e Reciclagem de Polímeros", "req": ["EMT042T"]},
    },
    "10º Período": {
        "ESTEMT2023": {"nome": "Estágio Supervisionado", "req": []},
        "TCC1EMT2023": {"nome": "Trabalho de Conclusão de Curso I", "req": []},
        "TCC2EMT2023": {"nome": "Trabalho de Conclusão de Curso II", "req": ["TCC1EMT2023"]},
    },
}


# Grade 2016 reconstruída a partir do fluxograma enviado pelo usuário.
# Quando a seta/relação de pré-requisito não pôde ser identificada com
# segurança na imagem, req=None impede uma liberação automática indevida.
MATRIZ_2016 = {
    "1º Período": {
        "EMT101": {"nome": "Introdução à Engenharia de Materiais", "req": []},
        "CCO016": {"nome": "Fundamentos de Programação", "req": []},
        "SOC002": {"nome": "Ciências Humanas e Sociais", "req": []},
        "MAT001": {"nome": "Cálculo I", "req": []},
        "MAT011": {"nome": "Geometria Analítica e Álgebra Linear", "req": []},
        "FIS104": {"nome": "Mecânica Geral", "req": []},
        "FIS114": {"nome": "Laboratório de Mecânica Geral", "req": []},
        "DES005": {"nome": "Desenho Técnico Básico", "req": []},
    },
    "2º Período": {
        "EMT037T": {"nome": "Ciência dos Materiais I - Teórica", "req": ["EMT101"]},
        "EMT037P": {"nome": "Ciência dos Materiais I - Experimental", "req": ["EMT101"]},
        "FIS203": {"nome": "Física Geral I", "req": ["MAT001"]},
        "FIS213": {"nome": "Física Experimental I", "req": ["MAT001"]},
        "MAT002": {"nome": "Cálculo II", "req": ["MAT001"]},
        "EMT102": {"nome": "Química Geral", "req": []},
        "BAC002": {"nome": "Língua Comum", "req": []},
        "QUI112": {"nome": "Química Experimental", "req": None},
        "DES204": {"nome": "Desenho Técnico Auxiliado por Computador", "req": ["DES005"]},
    },
    "3º Período": {
        "EMT038": {"nome": "Ciência dos Materiais II", "req": ["EMT037T"]},
        "EMT039": {"nome": "Termodinâmica", "req": ["EMT038", "EMT103"]},
        "EME303": {"nome": "Mecânica Vetorial / Estática", "req": ["FIS104"]},
        "FIS403": {"nome": "Física Geral III", "req": ["FIS203", "MAT002"]},
        "MAT003": {"nome": "Cálculo III", "req": ["MAT002"]},
        "EMT103": {"nome": "Físico-Química", "req": ["EMT102", "MAT001"]},
        "QUI022": {"nome": "Química Orgânica", "req": ["EMT102"]},
    },
    "4º Período": {
        "EMT069": {"nome": "Diagrama de Fases", "req": None},
        "EME404": {"nome": "Mecânica Vetorial / Dinâmica", "req": None},
        "EME405T": {"nome": "Resistência dos Materiais - Teórica", "req": ["EME303"]},
        "EME405P": {"nome": "Resistência dos Materiais - Experimental", "req": ["EME303"]},
        "MAT012": {"nome": "Cálculo Numérico", "req": None},
        "MAT021": {"nome": "Equações Diferenciais I", "req": ["MAT002"]},
        "MAT013": {"nome": "Probabilidade e Estatística", "req": ["MAT002"]},
        "QUI105": {"nome": "Química Analítica", "req": ["EMT102"]},
        "QUI115": {"nome": "Química Analítica Experimental", "req": ["EMT102"]},
    },
    "5º Período": {
        "EMT002T": {"nome": "Materiais Cerâmicos - Teórica", "req": ["EMT039"]},
        "EMT002P": {"nome": "Materiais Cerâmicos - Experimental", "req": ["EMT039"]},
        "EME313T": {"nome": "Fenômenos de Transporte I - Teórica", "req": ["MAT003", "MAT021"]},
        "EME313P": {"nome": "Fenômenos de Transporte I - Experimental", "req": ["MAT003"]},
        "EMT072": {"nome": "Produção de Ligas", "req": ["EMT038"]},
        "EME505T": {"nome": "Resistência dos Materiais II - Teórica", "req": ["EME405T"]},
        "EME505P": {"nome": "Resistência dos Materiais II - Experimental", "req": ["EME405T"]},
        "EMT062": {"nome": "Introdução aos Polímeros", "req": None},
        "EMT070": {"nome": "Materiais e Ambiente", "req": []},
        "MAT022": {"nome": "Equações Diferenciais II", "req": None},
    },
    "6º Período": {
        "EMT049T": {"nome": "Conformação de Metais - Teórica", "req": ["EMT002T"]},
        "EMT049P": {"nome": "Conformação de Metais - Experimental", "req": ["EMT002P"]},
        "EME412T": {"nome": "Fenômenos de Transporte II - Teórica", "req": ["EME313T"]},
        "EME412P": {"nome": "Fenômenos de Transporte II - Experimental", "req": ["EME313T"]},
        "EMT047T": {"nome": "Estrutura e Propriedades dos Polímeros", "req": ["EMT062"]},
        "EMT147P": {"nome": "Estrutura e Propriedades dos Polímeros - Experimental", "req": ["EMT047T"]},
        "EME039T": {"nome": "Fratura de Materiais - Teórica", "req": None},
        "EME039P": {"nome": "Fratura de Materiais - Experimental", "req": None},
        "EMT071": {"nome": "Processos de Fabricação I", "req": ["EMT072"]},
        "EMT064P": {"nome": "Processos de Fabricação I - Experimental", "req": ["EMT072"]},
        "EMT063": {"nome": "Reologia", "req": ["EMT062"]},
    },
    "7º Período": {
        "EMT024T": {"nome": "Processamento de Materiais Cerâmicos - Teórica", "req": ["EMT049T"]},
        "EMT024P": {"nome": "Processamento de Materiais Cerâmicos - Experimental", "req": ["EMT049P"]},
        "EMT025T": {"nome": "Técnicas de Caracterização de Materiais", "req": ["EMT072"]},
        "EMT125P": {"nome": "Técnicas de Caracterização de Materiais - Experimental", "req": ["EMT072"]},
        "EMT030": {"nome": "Fundamentos de Oxidação e Corrosão de Metais", "req": ["EMT039"]},
        "EMT066T": {"nome": "Tratamento Térmico - Teórica", "req": ["EMT039"]},
        "EMT066P": {"nome": "Tratamento Térmico - Experimental", "req": ["EMT039"]},
        "EMT045P": {"nome": "Síntese de Polímeros - Experimental", "req": None},
        "EMT045T": {"nome": "Síntese de Polímeros - Teórica", "req": None},
        "EMT044": {"nome": "Tecnologia de Compósitos", "req": None},
    },
    "8º Período": {
        "EMT027T": {"nome": "Vidros e Vitrocerâmicos", "req": ["EMT002T"]},
        "EMT046": {"nome": "Processamento Aplicado de Materiais Cerâmicos", "req": ["EMT024T"]},
        "EMT065T": {"nome": "Processos de Fabricação II", "req": ["EMT071"]},
        "EMT022T": {"nome": "Tratamento Superficial de Metais", "req": ["EMT030"]},
        "EMT029": {"nome": "Processamento de Compósitos", "req": None},
        "EMT042T": {"nome": "Processamento de Polímeros - Teórica", "req": ["EMT047T", "EMT045T"]},
        "EMT142P": {"nome": "Processamento de Polímeros - Experimental", "req": ["EMT047T"]},
        "EPR220": {"nome": "Higiene e Segurança do Trabalho", "req": []},
        "EPR002": {"nome": "Organização Industrial e Administração", "req": []},
    },
    "9º Período": {
        "ECN001": {"nome": "Economia", "req": []},
        "EAM002": {"nome": "Ciência do Ambiente", "req": []},
        "EMT068": {"nome": "Aditivos e Reciclagem de Polímeros", "req": ["EMT042T"]},
    },
    "10º Período": {
        "EstupServ-069": {"nome": "Estágio Supervisionado (306 h; código conforme fluxograma)", "req": None},
        "TCC2016": {"nome": "Trabalho de Conclusão de Curso (128 h; código não legível no fluxograma)", "req": None},
    },
}

MATRIZES = {
    "2023": MATRIZ_2023,
    "2016": MATRIZ_2016,
}


# ============================================================
# FUNÇÕES AUXILIARES
# ============================================================


def todas_as_disciplinas(matriz):
    """Retorna um dicionário código -> dados para a matriz selecionada."""
    resultado = {}
    for periodo, materias in matriz.items():
        for codigo, dados in materias.items():
            resultado[codigo] = {**dados, "periodo": periodo}
    return resultado


def chave_checkbox(grade, codigo):
    return f"concluida_{grade}_{codigo}"


def inicializar_estado(grade, disciplinas):
    for codigo in disciplinas:
        chave = chave_checkbox(grade, codigo)
        if chave not in st.session_state:
            st.session_state[chave] = False


def disciplinas_concluidas(grade, disciplinas):
    return {
        codigo
        for codigo in disciplinas
        if st.session_state.get(chave_checkbox(grade, codigo), False)
    }


def marcar_periodo(grade, matriz, periodo, valor):
    for codigo in matriz[periodo]:
        st.session_state[chave_checkbox(grade, codigo)] = valor


def limpar_todas(grade, disciplinas):
    for codigo in disciplinas:
        st.session_state[chave_checkbox(grade, codigo)] = False


def escapar(texto):
    return html.escape(str(texto))


def renderizar_disponivel(codigo, dados, corequisitos_pendentes=None):
    aviso_coreq = ""
    if corequisitos_pendentes:
        codigos = ", ".join(escapar(item) for item in corequisitos_pendentes)
        aviso_coreq = (
            f'<span class="aviso-requisito">Correquisito(s) para cursar simultaneamente: {codigos}</span>'
        )
    st.markdown(
        '<div class="sugestao-item">'
        f'<strong>{escapar(codigo)}</strong> - {escapar(dados["nome"])}'
        f'{aviso_coreq}'
        '</div>',
        unsafe_allow_html=True,
    )


def renderizar_bloqueada(codigo, dados, faltantes):
    faltantes_html = ", ".join(escapar(item) for item in faltantes)
    st.markdown(
        '<div class="bloqueada-requisito">'
        f'<strong>{escapar(codigo)}</strong> - {escapar(dados["nome"])}'
        f'<span class="aviso-requisito">Falta concluir: {faltantes_html}</span>'
        '</div>',
        unsafe_allow_html=True,
    )


def renderizar_pendente(codigo, dados):
    st.markdown(
        '<div class="pendente-validacao">'
        f'<strong>{escapar(codigo)}</strong> - {escapar(dados["nome"])}'
        '<span class="aviso-validacao">Pré-requisitos não identificados com segurança no fluxograma. '
        'A disciplina não será liberada automaticamente até a conferência da regra.</span>'
        '</div>',
        unsafe_allow_html=True,
    )


# ============================================================
# CABEÇALHO
# ============================================================

st.markdown(
    '<div class="brand-container">'
    '<div class="brand-caemt">CAEMT</div>'
    '<div class="brand-unifei">UNIFEI</div>'
    '</div>',
    unsafe_allow_html=True,
)

st.markdown("<h1>Fluxograma Inteligente</h1>", unsafe_allow_html=True)

st.markdown(
    '<p class="subtitle">'
    'Escolha a matriz curricular e marque apenas as disciplinas que você já concluiu.'
    '</p>',
    unsafe_allow_html=True,
)


# ============================================================
# SELEÇÃO DA MATRIZ
# ============================================================

col_grade = st.columns([1.2])[0]

with col_grade:
    grade_versao = st.selectbox(
        "Grade curricular:",
        options=["2023", "2016"],
        index=0,
    )


MATRIZ_ATUAL = MATRIZES[grade_versao]
DISCIPLINAS = todas_as_disciplinas(MATRIZ_ATUAL)
inicializar_estado(grade_versao, DISCIPLINAS)

st.markdown(
    '<div class="semester-badge-container">'
    f'<div class="semester-badge">Matriz curricular {escapar(grade_versao)} · Análise de pré-requisitos</div>'
    '</div>',
    unsafe_allow_html=True,
)

if grade_versao == "2016":
    st.info(
        "Na matriz 2016, alguns vínculos do fluxograma não puderam ser identificados "
        "com segurança. Esses componentes aparecem como pendentes de validação e "
        "não são liberados automaticamente. A imagem também não apresenta uma legenda "
        "que permita classificar todas as setas como pré-requisitos ou correquisitos."
    )


# ============================================================
# CONTROLES RÁPIDOS
# ============================================================

controle1, espaco = st.columns([1, 5])

with controle1:
    if st.button(
        "Limpar seleção",
        key=f"limpar_{grade_versao}",
        use_container_width=True,
    ):
        limpar_todas(grade_versao, DISCIPLINAS)
        st.rerun()


st.markdown("---")


# ============================================================
# LAYOUT PRINCIPAL
# ============================================================

col_esquerda, col_direita = st.columns([1.18, 0.82], gap="large")


# ============================================================
# COLUNA ESQUERDA - TODAS AS DISCIPLINAS
# ============================================================

with col_esquerda:
    st.markdown("### 1. Disciplinas concluídas")
    st.caption("Abra os períodos e marque somente o que já foi concluído.")

    for periodo, materias in MATRIZ_ATUAL.items():
        concluidas_periodo = sum(
            1
            for codigo in materias
            if st.session_state.get(chave_checkbox(grade_versao, codigo), False)
        )

        titulo = f"{periodo} - {concluidas_periodo}/{len(materias)} concluídas"

        with st.expander(
            titulo,
            expanded=periodo in {"1º Período", "2º Período"},
        ):
            botao1, botao2 = st.columns(2)

            with botao1:
                if st.button(
                    "Marcar período inteiro",
                    key=f"marcar_{grade_versao}_{periodo}",
                    use_container_width=True,
                ):
                    marcar_periodo(grade_versao, MATRIZ_ATUAL, periodo, True)
                    st.rerun()

            with botao2:
                if st.button(
                    "Desmarcar período",
                    key=f"desmarcar_{grade_versao}_{periodo}",
                    use_container_width=True,
                ):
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
