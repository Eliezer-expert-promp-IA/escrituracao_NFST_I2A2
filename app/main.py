from __future__ import annotations

import logging
import sys
from datetime import datetime
from pathlib import Path

# Garantir que o diretório raiz (pai de "app/") esteja no sys.path para imports "from app.*"
ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import streamlit as st

from app.agents.orchestrator import OrchestratorAgent
from app.utils.config import load_config
from app.utils.logging_config import configure_logging


# Setup
cfg = load_config()
configure_logging(cfg.log_dir)
logger = logging.getLogger(__name__)

st.set_page_config(page_title="Agente Contábil e Fiscal", layout="wide")

st.title("Agente Contábil e Fiscal")
st.caption("NFST e ISS - Protótipo open-source")

orchestrator = OrchestratorAgent()

with st.sidebar:
    st.header("Menu")
    choice = st.selectbox("Selecione o módulo", ["Escrituração de NFST", "Cálculo do ISS"])

if choice == "Escrituração de NFST":
    st.subheader("Escrituração de NFST")
    uploaded_files = st.file_uploader(
        "Envie arquivos (PDF/Imagem/ZIP)", type=["pdf", "png", "jpg", "jpeg", "zip"], accept_multiple_files=True
    )
    output_dir = Path("app/data/output") / datetime.now().strftime("%Y%m%d_%H%M%S")

    if st.button("Processar"):
        temp_paths: list[Path] = []
        for uf in uploaded_files:
            temp_path = output_dir / uf.name
            temp_path.parent.mkdir(parents=True, exist_ok=True)
            with open(temp_path, "wb") as f:
                f.write(uf.getbuffer())
            temp_paths.append(temp_path)
        with st.spinner("Processando..."):
            resp = orchestrator.handle_nfst(temp_paths, output_dir)
        if resp.success:
            st.success(resp.message)
            st.write("Prévia dos registros:")
            st.json(resp.payload["records"])  # type: ignore[index]
            excel_path = resp.payload["excel_path"]  # type: ignore[index]
            with open(excel_path, "rb") as f:
                st.download_button(
                    label="Baixar Planilha Excel",
                    data=f,
                    file_name=Path(excel_path).name,
                    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                )
        else:
            st.error(resp.message)

else:
    st.subheader("Cálculo do ISS")
    base_value = st.number_input("Base de cálculo (R$)", min_value=0.0, value=1000.0, step=10.0, format="%.2f")
    aliquota = st.number_input("Alíquota (%)", min_value=0.0, value=5.0, step=0.1, format="%.2f")

    if st.button("Calcular ISS"):
        resp = orchestrator.handle_iss(base_value, aliquota)
        if resp.success:
            st.success(resp.message)
            cols = st.columns(3)
            cols[0].metric("Base de Cálculo (R$)", f"{resp.payload['base_calculo']:.2f}")  # type: ignore[index]
            cols[1].metric("Alíquota (%)", f"{resp.payload['aliquota_percentual']:.2f}")  # type: ignore[index]
            cols[2].metric("Valor ISS (R$)", f"{resp.payload['valor_iss']:.2f}")  # type: ignore[index]
        else:
            st.error(resp.message)