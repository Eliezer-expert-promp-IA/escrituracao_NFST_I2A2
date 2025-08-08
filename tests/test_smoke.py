from pathlib import Path

from app.agents.orchestrator import OrchestratorAgent


def test_iss_calculation_smoke():
    orch = OrchestratorAgent()
    resp = orch.handle_iss(1000.0, 5.0)
    assert resp.success
    assert resp.payload["valor_iss"] == 50.0


def test_nfst_pipeline_smoke(tmp_path: Path):
    # cria arquivo fake
    f = tmp_path / "nota.pdf"
    f.write_bytes(b"fake")

    orch = OrchestratorAgent()
    resp = orch.handle_nfst([f], tmp_path)
    assert resp.success
    excel_path = Path(resp.payload["excel_path"])  # type: ignore[index]
    assert excel_path.exists()