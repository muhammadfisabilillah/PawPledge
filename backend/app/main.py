"""PawPledge backend (FastAPI) - serve model risiko long-stay.

Jalankan dari folder backend/:
    uvicorn app.main:app --reload --port 8000

Kontrak API:
    GET  /health     -> status backend
    POST /predict    -> skor risiko hewan baru (model diload dari models/)
Model belum ada sampai Fase 3 selesai -> /predict membalas 503 yang jelas,
bukan angka palsu.
"""
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

MODEL_PATH = Path(__file__).resolve().parents[2] / "models" / "model.pkl"

app = FastAPI(title="PawPledge API", version="0.1.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)


class PetProfile(BaseModel):
    """Profil hewan baru persis seperti skema tabular v1 (Fase 2)."""

    type: int = Field(description="1=anjing, 2=kucing")
    age_months: float = Field(ge=0, description="umur dalam bulan")
    gender: int = Field(description="1=jantan, 2=betina, 3=tidak diketahui")
    breed1: int = 0
    breed2: int = 0
    color1: int = 0
    maturity_size: int = 0
    fur_length: int = 0
    vaccinated: int = Field(description="1=ya, 2=tidak, 3=tidak tahu")
    dewormed: int = Field(description="1=ya, 2=tidak, 3=tidak tahu")
    sterilized: int = Field(description="1=ya, 2=tidak, 3=tidak tahu")
    health: int = Field(description="1=sehat, 2=minor, 3=serius")
    fee: float = Field(default=0, ge=0)
    photo_amt: int = Field(default=0, ge=0)


class PredictResponse(BaseModel):
    risk_score: float = Field(description="P(AdoptionSpeed>=3), 0..1")
    risk_label: str = Field(description="Rendah | Sedang | Tinggi")
    reason_codes: list[str] = Field(description="faktor pendorong, bahasa manusia")


@app.get("/health")
def health() -> dict:
    return {
        "status": "ok",
        "model_loaded": MODEL_PATH.exists(),
        "model_path": str(MODEL_PATH),
    }


@app.post("/predict", response_model=PredictResponse)
def predict(profile: PetProfile):
    if not MODEL_PATH.exists():
        raise HTTPException(
            status_code=503,
            detail="Model belum dilatih (Fase 3). Jalankan pipeline training "
                   "lalu simpan artefak ke models/model.pkl.",
        )
    # TODO Fase 4: load model + pipeline encoding yang sama dengan notebook,
    # hitung skor & reason codes. Jangan pakai angka hardcoded.
    raise HTTPException(status_code=501, detail="Inference belum diimplementasikan.")
