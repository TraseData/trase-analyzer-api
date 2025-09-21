from fastapi import FastAPI, Query
import pandas as pd

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Trase Analyzer API is running!"}

@app.get("/funnel")
def get_funnel_data(sheet_url: str = Query(..., description="Google Sheets export URL")):
    """
    Fetch funnel data from Google Sheets CSV export
    Example:
    /funnel?sheet_url=https://docs.google.com/spreadsheets/d/.../export?format=csv
    """
    try:
        df = pd.read_csv(sheet_url)

        # نرجع أول 50 Row فقط عشان الأداء
        data_preview = df.head(50).to_dict(orient="records")

        return {
            "status": "ok",
            "rows": len(df),
            "columns": list(df.columns),
            "preview": data_preview
        }
    except Exception as e:
        return {"status": "error", "message": str(e)}
