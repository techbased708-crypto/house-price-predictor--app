# House Price Predictor (Streamlit App)

Linear Regression model (trained on Housing.csv) ke liye simple Streamlit UI.

## Files
- `app.py` — Streamlit app code
- `requirements.txt` — Python dependencies
- `linear_regression_model.pkl` — **Aapko yeh file khud add karni hai** (apni trained model wali pickle file), isi folder mein, `app.py` ke saath.

## Local par Run Karna

```bash
pip install -r requirements.txt
streamlit run app.py
```

Browser mein `http://localhost:8501` par app open ho jayegi.

## Free Deploy Karna (Streamlit Community Cloud)

1. **GitHub par repo banayein**
   - github.com par login karein → New Repository → naam dein (e.g. `house-price-app`)
   - Is folder ki teeno files (`app.py`, `requirements.txt`, `linear_regression_model.pkl`) us repo mein upload/push kar dein

   ```bash
   git init
   git add app.py requirements.txt linear_regression_model.pkl
   git commit -m "House price prediction streamlit app"
   git branch -M main
   git remote add origin https://github.com/<your-username>/house-price-app.git
   git push -u origin main
   ```

2. **Streamlit Community Cloud par deploy karein**
   - https://share.streamlit.io par jayein aur GitHub account se sign in karein
   - "New app" button dabayein
   - Apni repository (`house-price-app`), branch (`main`), aur main file (`app.py`) select karein
   - "Deploy" par click karein

3. Kuch minutes mein aapki app live ho jayegi, ek public URL ke saath (e.g. `https://house-price-app-xxxx.streamlit.app`) jo aap kisi ke saath bhi share kar sakte hain.

## Note
Agar model retrain karein ya features change karein, to `app.py` mein `FEATURE_ORDER` aur encoding maps (`YES_NO_MAP`, `FURNISHING_MAP`) ko us hisaab se update karna hoga.
