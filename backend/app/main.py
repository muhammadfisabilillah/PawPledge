"""PawPledge backend (FastAPI) - serve model risiko long-stay.

Jalankan dari folder backend/:
    uvicorn app.main:app --reload --port 8000

Kontrak API (FINAL Fase 1, lihat docs/MONEY_FLOW.md):
    GET  /health          -> status backend
    GET  /meta/options    -> enum label untuk dropdown frontend (sumber tunggal)
    POST /predict         -> skor risiko hewan baru (503 sampai model Fase 3 ada)
    POST /sponsor         -> catat sponsor SIMULASI ke ledger in-memory demo
    GET  /sponsors        -> daftar sponsor simulasi (filter ?pet_id=)
    GET  /sponsors/{id}   -> satu catatan sponsor

Field PetProfile identik dengan dictionary resmi Kaggle
PetFinder.my Adoption Prediction.
"""
import time
import uuid
from pathlib import Path
from typing import Literal

from fastapi import FastAPI, Header, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

MODEL_PATH = Path(__file__).resolve().parents[2] / "models" / "model.pkl"

app = FastAPI(title="PawPledge API", version="0.3.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- Enum resmi Kaggle dengan label Bahasa Melayu untuk UI -------------------
OPTIONS: dict[str, dict[int, str]] = {
    "type": {1: "Anjing", 2: "Kucing"},
    "gender": {1: "Jantan", 2: "Betina", 3: "Campuran (grup)"},
    "maturity_size": {0: "Tidak diketahui", 1: "Kecil", 2: "Sedang", 3: "Besar", 4: "Sangat besar"},
    "fur_length": {0: "Tidak diketahui", 1: "Pendek", 2: "Sedang", 3: "Panjang"},
    "vaccinated": {1: "Ya", 2: "Belum", 3: "Tidak tahu"},
    "dewormed": {1: "Ya", 2: "Belum", 3: "Tidak tahu"},
    "sterilized": {1: "Ya", 2: "Belum", 3: "Tidak tahu"},
    "health": {0: "Tidak diketahui", 1: "Sehat", 2: "Cedera minor", 3: "Cedera serius"},
}

# Kode care-gap (docs/MONEY_FLOW.md bagian 5A) - label donor Bahasa Melayu
CARE_GAP_LABELS: dict[str, str] = {
    "BELUM_VAKSIN": "Belum divaksin",
    "BELUM_DEWORM": "Belum diberi ubat cacing",
    "BELUM_STERIL": "Belum dimandulkan",
    "STATUS_TIDAK_PASTI": "Status kesihatan tidak pasti — perlu pemeriksaan",
    "CEDERA_MINOR": "Ada cedera minor",
    "CEDERA_SERIUS": "Cedera serius — perlu rawatan",
    "FEE_NOL": "Tiada yuran adopsi — sponsor anda adalah sumber dana utama",
    "FOTO_SEDIKIT": "Foto profil sangat sedikit",
    "USIA_LANJUT": "Hewan senior",
}


class PetProfile(BaseModel):
    """Profil hewan baru - skema FINAL Fase 1 (kolom Kaggle dalam kurung)."""

    type: int = Field(ge=1, le=2, description="Type: 1=Anjing, 2=Kucing")
    age_months: float = Field(ge=0, description="Age dalam bulan")
    gender: int = Field(ge=1, le=3, description="Gender: 1=Jantan, 2=Betina, 3=Campuran")
    breed1: int = Field(default=0, ge=0, description="Breed1, BreedID dari PetFinder-BreedLabels")
    breed2: int = Field(default=0, ge=0, description="Breed2 (0=purebred/tidak ada)")
    color1: int = Field(default=0, ge=0, description="Color1, ColorID dari PetFinder-ColorLabels")
    color2: int = Field(default=0, ge=0, description="Color2")
    color3: int = Field(default=0, ge=0, description="Color3")
    maturity_size: int = Field(default=0, ge=0, le=4, description="MaturitySize: 0=tidak diketahui, 1=Kecil..4=Sangat besar")
    fur_length: int = Field(default=0, ge=0, le=3, description="FurLength: 0=tidak diketahui, 1=Pendek, 2=Sedang, 3=Panjang")
    vaccinated: int = Field(ge=1, le=3, description="Vaccinated: 1=Ya, 2=Belum, 3=Tidak tahu")
    dewormed: int = Field(ge=1, le=3, description="Dewormed: 1=Ya, 2=Belum, 3=Tidak tahu")
    sterilized: int = Field(ge=1, le=3, description="Sterilized: 1=Ya, 2=Belum, 3=Tidak tahu")
    health: int = Field(ge=0, le=3, description="Health: 0=tidak diketahui, 1=Sehat, 2=Minor, 3=Serius")
    quantity: int = Field(default=1, ge=1, description="Quantity: jumlah hewan dalam profil")
    fee: float = Field(default=0, ge=0, description="Fee adopsi RM (0=gratis)")
    state: int = Field(default=0, ge=0, description="State, StateID dari PetFinder-StateLabels")
    video_amt: int = Field(default=0, ge=0, description="VideoAmt")
    photo_amt: int = Field(default=0, ge=0, description="PhotoAmt")


class PredictResponse(BaseModel):
    risk_score: float = Field(description="P(AdoptionSpeed>=3), 0..1")
    risk_label: str = Field(description="Rendah | Sedang | Tinggi")
    reason_codes: list[str] = Field(description="kode faktor pendorong (docs/MONEY_FLOW.md)")
    reason_labels: list[str] = Field(description="label donor Bahasa Melayu, sejajar reason_codes")
    sponsor_tier_rm: int = Field(description="tier rekomendasi: 5 | 15 | 30")
    sponsor_need: str = Field(description="kebutuhan yang dibiayai tier tsb (simulasi)")


# --- Ledger sponsor SIMULASI (demo) ------------------------------------------
# In-memory saja: hilang saat server restart. Bukan uang nyata, bukan DB
# produksi. Tujuan Fase 4B2: alur sponsor bisa diklik end-to-end oleh juri
# dengan anti double-click (idempotency) + rate-limit dasar per IP.
TIER_NEEDS: dict[int, str] = {
    5: "Makanan & kebersihan dasar ±7 hari [simulasi]",
    15: "Vaksinasi atau deworming [simulasi]",
    30: "Paket perawatan lanjutan (kontrol/sterilisasi via rescuer-vet) [simulasi]",
}


class SponsorRequest(BaseModel):
    pet_id: str = Field(min_length=1, max_length=120, description="ID profil hewan contoh/input baru")
    pet_name: str | None = Field(default=None, max_length=120)
    sponsor_name: str | None = Field(default=None, max_length=60)
    tier_rm: Literal[5, 15, 30] = Field(description="tier final Fase 1")
    need: str | None = Field(default=None, max_length=200, description="override teks kebutuhan; kosong = default tier")


class SponsorRecord(BaseModel):
    id: str
    pet_id: str
    pet_name: str | None
    sponsor_name: str | None
    tier_rm: int
    need: str
    status: str = "SIMULATED_PAID"
    simulated: bool = True
    idempotency_key: str | None
    created_at: float


_sponsors: dict[str, SponsorRecord] = {}
_by_idempotency: dict[str, SponsorRecord] = {}
_hits_by_ip: dict[str, list[float]] = {}
RATE_LIMIT_PER_MIN = 30


def _check_rate_limit(request: Request) -> None:
    ip = request.client.host if request.client else "unknown"
    now = time.time()
    hits = [t for t in _hits_by_ip.get(ip, []) if now - t < 60]
    if len(hits) >= RATE_LIMIT_PER_MIN:
        raise HTTPException(status_code=429, detail="Terlalu banyak permintaan sponsor. Coba lagi semenit lagi.")
    hits.append(now)
    _hits_by_ip[ip] = hits


def care_gap_codes(p: PetProfile) -> list[str]:
    """Care-gap deterministik dari profil (docs/MONEY_FLOW.md 5A). Tanpa model."""
    codes: list[str] = []
    if p.vaccinated == 2:
        codes.append("BELUM_VAKSIN")
    if p.dewormed == 2:
        codes.append("BELUM_DEWORM")
    if p.sterilized == 2:
        codes.append("BELUM_STERIL")
    if 3 in (p.vaccinated, p.dewormed, p.sterilized):
        codes.append("STATUS_TIDAK_PASTI")
    if p.health == 2:
        codes.append("CEDERA_MINOR")
    if p.health == 3:
        codes.append("CEDERA_SERIUS")
    if p.fee == 0:
        codes.append("FEE_NOL")
    if p.photo_amt <= 1:
        codes.append("FOTO_SEDIKIT")
    if p.age_months >= 36:
        codes.append("USIA_LANJUT")
    return codes


def recommend_tier(p: PetProfile) -> tuple[int, str]:
    """Tier sponsor final Fase 1: health -> RM30, gap vaksin/deworm -> RM15, else RM5."""
    if p.health >= 2:
        return 30, "Paket perawatan lanjutan (kontrol/sterilisasi via rescuer-vet) [simulasi]"
    if p.vaccinated != 1 or p.dewormed != 1:
        return 15, "Vaksinasi atau deworming [simulasi]"
    return 5, "Makanan & kebersihan dasar ±7 hari [simulasi]"


@app.get("/health")
def health() -> dict:
    return {
        "status": "ok",
        "model_loaded": MODEL_PATH.exists(),
        "model_path": str(MODEL_PATH),
        "version": app.version,
    }


@app.get("/meta/options")
def meta_options() -> dict:
    """Satu-satunya sumber enum untuk dropdown frontend. Jangan duplikasi di JS."""
    return OPTIONS


@app.post("/predict", response_model=PredictResponse)
def predict(profile: PetProfile):
    if not MODEL_PATH.exists():
        raise HTTPException(
            status_code=503,
            detail="Model belum dilatih (Fase 3). Jalankan pipeline training "
                   "lalu simpan artefak ke models/model.pkl.",
        )
    # TODO Fase 4: load model + encoding yang sama persis dengan notebook,
    # gabungkan faktor model dengan care_gap_codes(profile) di depan,
    # lalu isi sponsor_tier_rm dari recommend_tier(profile).
    raise HTTPException(status_code=501, detail="Inference belum diimplementasikan.")


@app.post("/sponsor", response_model=SponsorRecord, status_code=201)
def create_sponsor(
    payload: SponsorRequest,
    request: Request,
    idempotency_key: str | None = Header(default=None, alias="Idempotency-Key"),
):
    """Catat sponsor SIMULASI. Header Idempotency-Key mencegah klik ganda dobel."""
    _check_rate_limit(request)
    if idempotency_key and idempotency_key in _by_idempotency:
        return _by_idempotency[idempotency_key]
    record = SponsorRecord(
        id=uuid.uuid4().hex,
        pet_id=payload.pet_id,
        pet_name=payload.pet_name,
        sponsor_name=payload.sponsor_name,
        tier_rm=payload.tier_rm,
        need=payload.need or TIER_NEEDS[payload.tier_rm],
        idempotency_key=idempotency_key,
        created_at=time.time(),
    )
    _sponsors[record.id] = record
    if idempotency_key:
        _by_idempotency[idempotency_key] = record
    return record


@app.get("/sponsors", response_model=list[SponsorRecord])
def list_sponsors(pet_id: str | None = None) -> list[SponsorRecord]:
    records = list(_sponsors.values())
    if pet_id:
        records = [r for r in records if r.pet_id == pet_id]
    return records


@app.get("/sponsors/{sponsor_id}", response_model=SponsorRecord)
def get_sponsor(sponsor_id: str) -> SponsorRecord:
    record = _sponsors.get(sponsor_id)
    if record is None:
        raise HTTPException(status_code=404, detail="Catatan sponsor tidak ditemukan.")
    return record
