import { useState } from "react";

// PawPledge frontend (skeleton Fase 4).
// Skor datang dari backend FastAPI (Python). Selama Fase 1-3 backend
// membalas 503 "model belum dilatih" dan UI menampilkannya dengan jujur.

const API_BASE = import.meta.env.VITE_API_BASE_URL ?? "/api";

const initial = {
  type: 1,
  age_months: 3,
  gender: 2,
  vaccinated: 2,
  dewormed: 2,
  sterilized: 2,
  health: 1,
  fee: 0,
  photo_amt: 3,
};

export default function App() {
  const [form, setForm] = useState(initial);
  const [result, setResult] = useState(null);
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  async function onSubmit(e) {
    e.preventDefault();
    setLoading(true);
    setError("");
    setResult(null);
    try {
      const res = await fetch(`${API_BASE}/predict`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          ...form,
          age_months: Number(form.age_months),
          fee: Number(form.fee),
          photo_amt: Number(form.photo_amt),
        }),
      });
      const data = await res.json();
      if (!res.ok) throw new Error(data.detail ?? `HTTP ${res.status}`);
      setResult(data);
    } catch (err) {
      setError(
        `${err.message} — backend belum jalan atau model belum dilatih (Fase 3).`
      );
    } finally {
      setLoading(false);
    }
  }

  const num = (key) => (e) =>
    setForm({ ...form, [key]: e.target.value });

  return (
    <main style={{ maxWidth: 640, margin: "2rem auto", fontFamily: "system-ui" }}>
      <h1>PawPledge</h1>
      <p>
        Sponsor hewan yang paling lama menunggu — dinilai data, bukan sekadar
        tombol donasi. Data contoh bersumber dari PetFinder.my (Kaggle).
      </p>

      <form onSubmit={onSubmit}>
        <label>
          Jenis hewan
          <select value={form.type} onChange={num("type")}>
            <option value={1}>Anjing</option>
            <option value={2}>Kucing</option>
          </select>
        </label>{" "}
        <label>
          Umur (bulan) <input type="number" min="0" value={form.age_months} onChange={num("age_months")} />
        </label>{" "}
        <label>
          Kesehatan
          <select value={form.health} onChange={num("health")}>
            <option value={1}>Sehat</option>
            <option value={2}>Minor</option>
            <option value={3}>Serius</option>
          </select>
        </label>{" "}
        <label>
          Vaksin
          <select value={form.vaccinated} onChange={num("vaccinated")}>
            <option value={1}>Sudah</option>
            <option value={2}>Belum</option>
            <option value={3}>Tidak tahu</option>
          </select>
        </label>{" "}
        <label>
          Gender
          <select value={form.gender} onChange={num("gender")}>
            <option value={1}>Jantan</option>
            <option value={2}>Betina</option>
            <option value={3}>Campuran (grup)</option>
          </select>
        </label>{" "}
        <label>
          Deworm
          <select value={form.dewormed} onChange={num("dewormed")}>
            <option value={1}>Sudah</option>
            <option value={2}>Belum</option>
            <option value={3}>Tidak tahu</option>
          </select>
        </label>{" "}
        <label>
          Steril
          <select value={form.sterilized} onChange={num("sterilized")}>
            <option value={1}>Sudah</option>
            <option value={2}>Belum</option>
            <option value={3}>Tidak tahu</option>
          </select>
        </label>{" "}
        <button type="submit" disabled={loading}>
          {loading ? "Menghitung…" : "Hitung risiko & lihat paket sponsor"}
        </button>
      </form>

      {error && <p role="alert">⚠️ {error}</p>}
      {result && (
        <section>
          <h2>Skor risiko: {(result.risk_score * 100).toFixed(0)}% — {result.risk_label}</h2>
          <ul>
            {result.reason_codes.map((r) => (
              <li key={r}>{r}</li>
            ))}
          </ul>
        </section>
      )}
    </main>
  );
}
