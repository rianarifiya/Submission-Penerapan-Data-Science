import sys
from pathlib import Path
import joblib
import pandas as pd

MODEL_PATH = Path("model/attrition_pipeline.joblib")
DROP_COLS = ["Attrition", "EmployeeId", "EmployeeCount", "Over18", "StandardHours"]


def risk_level(prob: float) -> str:
    if prob >= 0.7:
        return "Tinggi"
    if prob >= 0.5:
        return "Sedang"
    return "Rendah"


def main():
    if len(sys.argv) < 2:
        print("Penggunaan: python prediction.py <path_csv>")
        sys.exit(1)

    csv_path = Path(sys.argv[1])
    if not csv_path.exists():
        print(f"File tidak ditemukan: {csv_path}")
        sys.exit(1)

    if not MODEL_PATH.exists():
        print(f"Model tidak ditemukan: {MODEL_PATH}")
        sys.exit(1)

    df = pd.read_csv(csv_path)
    pipeline = joblib.load(MODEL_PATH)

    employee_ids = df["EmployeeId"] if "EmployeeId" in df.columns else df.index
    X = df.drop(columns=[c for c in DROP_COLS if c in df.columns], errors="ignore")

    # Ambil hanya kolom yang dibutuhkan pipeline (aman jika CSV berisi kolom label tambahan)
    expected_cols = list(pipeline.named_steps["prep"].feature_names_in_)
    X = X[expected_cols]

    probs = pipeline.predict_proba(X)[:, 1]
    preds = (probs >= 0.5).astype(int)

    result = pd.DataFrame({
        "EmployeeId": employee_ids,
        "Attrition_Probability": probs.round(4),
        "Predicted_Attrition": preds,
        "Risk_Level": [risk_level(p) for p in probs],
    }).sort_values("Attrition_Probability", ascending=False)

    out_path = Path("data/prediction_results.csv")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    result.to_csv(out_path, index=False)

    print(f"Prediksi selesai untuk {len(result)} karyawan.")
    print(f"Hasil disimpan ke: {out_path}")
    print(result.head(10).to_string(index=False))


if __name__ == "__main__":
    main()
