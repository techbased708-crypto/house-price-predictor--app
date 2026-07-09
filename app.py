import streamlit as st
import pandas as pd
import pickle
import os

# -----------------------------
# Page config
# -----------------------------
st.set_page_config(
    page_title="House Price Predictor",
    page_icon="🏠",
    layout="centered"
)

# -----------------------------
# Load the trained model
# -----------------------------
MODEL_PATH = os.path.join(os.path.dirname(__file__), "linear_regression_model.pkl")

@st.cache_resource
def load_model():
    with open(MODEL_PATH, "rb") as f:
        model = pickle.load(f)
    return model

try:
    model = load_model()
except FileNotFoundError:
    st.error(
        "⚠️ Model file 'linear_regression_model.pkl' not found. "
        "Please place it in the same folder as this app.py file."
    )
    st.stop()

# -----------------------------
# Manual encoding maps
# (These match sklearn's LabelEncoder alphabetical ordering
#  used during training in the notebook)
# -----------------------------
YES_NO_MAP = {"no": 0, "yes": 1}
FURNISHING_MAP = {"furnished": 0, "semi-furnished": 1, "unfurnished": 2}

FEATURE_ORDER = [
    "area", "bedrooms", "bathrooms", "stories",
    "mainroad", "guestroom", "basement", "hotwaterheating",
    "airconditioning", "parking", "prefarea", "furnishingstatus"
]

# -----------------------------
# UI
# -----------------------------
st.title("🏠 House Price Prediction")
st.write(
    "Yeh app ek trained **Linear Regression** model use karti hai "
    "ghar ki details ke basis par price predict karne ke liye."
)

st.divider()
st.subheader("House ki Details Darj Karein")

col1, col2 = st.columns(2)

with col1:
    area = st.number_input("Area (sq ft)", min_value=100, max_value=20000, value=3000, step=50)
    bedrooms = st.number_input("Bedrooms", min_value=1, max_value=10, value=3, step=1)
    bathrooms = st.number_input("Bathrooms", min_value=1, max_value=10, value=2, step=1)
    stories = st.number_input("Stories", min_value=1, max_value=5, value=2, step=1)
    parking = st.number_input("Parking Spaces", min_value=0, max_value=5, value=2, step=1)
    furnishingstatus = st.selectbox(
        "Furnishing Status",
        options=["furnished", "semi-furnished", "unfurnished"]
    )

with col2:
    mainroad = st.selectbox("Main Road Access", options=["yes", "no"])
    guestroom = st.selectbox("Guest Room", options=["yes", "no"])
    basement = st.selectbox("Basement", options=["yes", "no"])
    hotwaterheating = st.selectbox("Hot Water Heating", options=["yes", "no"])
    airconditioning = st.selectbox("Air Conditioning", options=["yes", "no"])
    prefarea = st.selectbox("Preferred Area", options=["yes", "no"])

st.divider()

if st.button("🔮 Predict Price", use_container_width=True, type="primary"):
    input_dict = {
        "area": area,
        "bedrooms": bedrooms,
        "bathrooms": bathrooms,
        "stories": stories,
        "mainroad": YES_NO_MAP[mainroad],
        "guestroom": YES_NO_MAP[guestroom],
        "basement": YES_NO_MAP[basement],
        "hotwaterheating": YES_NO_MAP[hotwaterheating],
        "airconditioning": YES_NO_MAP[airconditioning],
        "parking": parking,
        "prefarea": YES_NO_MAP[prefarea],
        "furnishingstatus": FURNISHING_MAP[furnishingstatus],
    }

    input_df = pd.DataFrame([input_dict])[FEATURE_ORDER]

    prediction = model.predict(input_df)[0]

    st.success(f"### Predicted House Price: Rs. {prediction:,.0f}")

    with st.expander("Model ko diye gaye input values dekhein"):
        st.dataframe(input_df)

st.divider()
st.caption("Built with Streamlit • Linear Regression Model")
