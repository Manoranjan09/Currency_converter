import streamlit as st
import requests

# Page Config
st.set_page_config(
    page_title="Universal Currency Converter",
    page_icon="🌍",
    layout="centered"
)

# Title
st.title("🌍 Universal Currency Converter")

st.write("Convert any currency instantly using real-time exchange rates.")

# Full Currency List
currencies = [
    "USD", "INR", "EUR", "GBP", "JPY",
    "AUD", "CAD", "CNY", "SGD", "AED",
    "PKR", "RUB", "CHF", "KRW", "BRL",
    "SAR", "THB", "MYR", "ZAR", "NPR",
    "BDT", "LKR", "HKD", "NZD", "TRY",
    "SEK", "NOK", "DKK", "PLN", "MXN"
]

# Amount Input
amount = st.number_input(
    "💰 Enter Amount",
    min_value=1.0,
    value=1.0
)

# Create Two Columns
col1, col2 = st.columns(2)

# From Currency
with col1:

    base_currency = st.selectbox(
        "🌎 From Currency",
        currencies,
        index=0
    )

# To Currency
with col2:

    target_currency = st.selectbox(
        "🏳️ To Currency",
        currencies,
        index=1
    )

# Swap Button
if st.button("🔄 Swap Currencies"):

    base_currency, target_currency = (
        target_currency,
        base_currency
    )

# Convert Button
if st.button("🚀 Convert Currency"):

    url = (
        f"https://v6.exchangerate-api.com/v6/"
        f"c754eab14ffab33112e380ca/pair/"
        f"{base_currency}/{target_currency}"
    )

    response = requests.get(url)

    data = response.json()

    # API Success
    if "conversion_rate" in data:

        conversion_rate = data["conversion_rate"]

        converted_amount = amount * conversion_rate

        st.success(
            f"{amount} {base_currency} = "
            f"{converted_amount:.2f} {target_currency}"
        )

        st.info(
            f"1 {base_currency} = "
            f"{conversion_rate:.4f} {target_currency}"
        )

    else:

        st.error("❌ API Error")

        st.write(data)

# Footer
st.markdown("---")

st.caption("Built with Streamlit ❤️")