import streamlit as st
import requests
import pandas as pd
from datetime import datetime

# === YOUR 14 CURRENCIES ONLY ===
CURRENCIES = ["SAR", "AED", "KWD", "QAR", "OMR", "CAD", "USD", "AUD", "INR", "RUB", "EUR", "JPY", "CNY", "GBP"]

API_KEY = "37bf2a36e609e5a465337b7b"
BASE_URL = f"https://v6.exchangerate-api.com/v6/{API_KEY}"

@st.cache_data(ttl=300)
def get_rates(base_currency):
    try:
        url = BASE_URL + f"/latest/{base_currency}"
        response = requests.get(url)
        data = response.json()
        if data.get("result") == "success":
            return {k: v for k, v in data["conversion_rates"].items() if k in CURRENCIES}
        return {}
    except:
        return {curr: 1.0 for curr in CURRENCIES}

st.set_page_config(layout="wide", page_title="Currency Pro")

# === PROFESSIONAL BANKING FONT ===
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
html, body, [class*="css"]  {
    font-family: 'Inter', sans-serif !important;
}
h1 {font-weight: 600; color: #1e293b;}
.stMetric > label {font-weight: 500; color: #475569;}
</style>
""", unsafe_allow_html=True)

st.markdown("# 💱GLOBALEX ")
st.caption("GlobalEx Pro is your daily companion for 3.5 million Indian workers in Saudi Arabia, UAE, Qatar, and GCC countries. Convert GCC salaries to INR after bank fees, split restaurant bills among friends instantly, plan shopping budgets, or track live Bitcoin and Ethereum prices from Binance updating every 30 seconds. Supporting SAR, AED, KWD, QAR, OMR, CAD, USD, AUD, INR, RUB, EUR, JPY, CNY, and GBP - all rates refresh every 5 minutes with banking-grade accuracy.")

# === CLEAN TABS (NO SIDEBAR) ===
tab1, tab2, tab3, tab4, tab5, tab6, tab7 = st.tabs([
    "🔄 Converter", "💰 Salary", "🍽️ Bill Split", "🛒 Shopping", 
    "✈️ Travel", "₿ Crypto", "📊 Monitor"
])

# === TAB 1: CONVERTER ===
with tab1:
    st.subheader("Universal Converter")
    col1, col2, col3 = st.columns(3)
    with col1: from_curr = st.selectbox("From", CURRENCIES, key="tab1_from")
    with col2: to_curr = st.selectbox("To", CURRENCIES, key="tab1_to")
    with col3: amount = st.number_input("Amount", 0.01, 100000.0, 1000.0, key="tab1_amount")
    
    if st.button("Convert", use_container_width=True):
        rates = get_rates(from_curr)
        rate = rates.get(to_curr, 1.0)
        result = amount * rate
        colA, colB = st.columns(2)
        colA.metric(f"{amount:,.2f} {from_curr}", f"{result:,.2f} {to_curr}")
        colB.metric("Rate", f"1 {from_curr}", f"{rate:.4f} {to_curr}")

# === TAB 2: SALARY ===
with tab2:
    st.subheader("Salary → Remittance")
    col1, col2 = st.columns(2)
    with col1:
        salary = st.number_input("Salary", 1000.0, 50000.0, 5000.0, key="tab2_salary")
        salary_curr = st.selectbox("Currency", CURRENCIES, key="tab2_salary_curr")
    with col2: fee = st.slider("Fee %", 0.0, 10.0, 5.0, key="tab2_fee")
    
    if st.button("Calculate Net", key="tab2_calc"):
        rates = get_rates(salary_curr)
        gross_inr = salary * rates.get("INR", 1.0)
        net_inr = gross_inr * (1 - fee/100)
        col1.metric("Gross INR", f"₹{gross_inr:,.0f}")
        col2.metric("Net INR", f"₹{net_inr:,.0f}")

# === TAB 3: BILL SPLIT ===
with tab3:
    st.subheader("Bill Splitter")
    col1, col2, col3 = st.columns(3)
    with col1: bill = st.number_input("Bill", 10.0, 5000.0, 250.0, key="tab3_bill")
    with col2: bill_curr = st.selectbox("Currency", CURRENCIES, key="tab3_bill_curr")
    with col3: people = st.number_input("People", 1, 20, 4, key="tab3_people")
    
    if st.button("Split", key="tab3_split"):
        per_person = bill / people
        rates = get_rates(bill_curr)
        per_person_inr = per_person * rates.get("INR", 1.0)
        col1.metric("Per Person", f"{per_person:.1f} {bill_curr}")
        col2.metric("Per Person INR", f"₹{per_person_inr:.0f}")

# === TAB 4: SHOPPING ===
with tab4:
    st.subheader("Shopping Budget")
    col1, col2 = st.columns(2)
    with col1:
        budget = st.number_input("Budget", 50.0, 10000.0, 500.0, key="tab4_budget")
        shop_curr = st.selectbox("Shop Currency", CURRENCIES, key="tab4_shop")
    with col2: home_curr = st.selectbox("Home Currency", CURRENCIES, key="tab4_home")
    
    if st.button("Convert Budget", key="tab4_convert"):
        rates = get_rates(shop_curr)
        home_budget = budget * rates.get(home_curr, 1.0)
        st.metric(f"{budget} {shop_curr}", f"{home_budget:.1f} {home_curr}")

# === TAB 5: TRAVEL ===
with tab5:
    st.subheader("Travel Planner")
    col1, col2 = st.columns(2)
    with col1:
        days = st.slider("Days", 1, 60, 7, key="tab5_days")
        daily = st.number_input("Daily Budget", 20.0, 1000.0, 100.0, key="tab5_daily")
        trip_curr = st.selectbox("Currency", CURRENCIES, key="tab5_trip")
    with col2: home_curr = st.selectbox("Home", CURRENCIES, key="tab5_home")
    
    total = daily * days
    rates = get_rates(trip_curr)
    home_total = total * rates.get(home_curr, 1.0)
    col1.metric("Total Trip", f"{total:.0f} {trip_curr}")
    col2.metric("Home Total", f"{home_total:.0f} {home_curr}")

# === TAB 6: CRYPTO ===
# === TAB 6: LIVE CRYPTO TOP 5 ===
# === TAB 6: LIVE CRYPTO WITH COINGECKO ===
with tab6:
    st.subheader("₿ Top 5 Crypto - LIVE CoinGecko API")
    
    @st.cache_data(ttl=30)  # Updates every 30 seconds
    def get_live_crypto_coingecko():
        try:
            url = "https://api.coingecko.com/api/v3/simple/price"
            params = {
                "ids": "bitcoin,ethereum,binancecoin,solana,ripple",
                "vs_currencies": "usd,inr",
                "include_24hr_change": "true"
            }
            response = requests.get(url, params=params, timeout=10)
            response.raise_for_status()
            data = response.json()
            
            return {
                "BTC": {
                    "usd": float(data["bitcoin"]["usd"]),
                    "inr": float(data["bitcoin"]["inr"]),
                    "change_24h": data["bitcoin"]["usd_24h_change"]
                },
                "ETH": {
                    "usd": float(data["ethereum"]["usd"]),
                    "inr": float(data["ethereum"]["inr"]),
                    "change_24h": data["ethereum"]["usd_24h_change"]
                },
                "BNB": {
                    "usd": float(data["binancecoin"]["usd"]),
                    "inr": float(data["binancecoin"]["inr"]),
                    "change_24h": data["binancecoin"]["usd_24h_change"]
                },
                "SOL": {
                    "usd": float(data["solana"]["usd"]),
                    "inr": float(data["solana"]["inr"]),
                    "change_24h": data["solana"]["usd_24h_change"]
                },
                "XRP": {
                    "usd": float(data["ripple"]["usd"]),
                    "inr": float(data["ripple"]["inr"]),
                    "change_24h": data["ripple"]["usd_24h_change"]
                }
            }
        except Exception as e:
            st.error(f"CoinGecko API error: {str(e)}")
            return None
    
    # Get live data
    crypto_live = get_live_crypto_coingecko()
    
    if crypto_live:
        # Display Top 5 with USD prices and 24h change
        col1, col2, col3 = st.columns(3)
        col1.metric("Bitcoin BTC", f"${crypto_live['BTC']['usd']:,.0f}", 
                   delta=f"{crypto_live['BTC']['change_24h']:.1f}%")
        col2.metric("Ethereum ETH", f"${crypto_live['ETH']['usd']:,.0f}", 
                   delta=f"{crypto_live['ETH']['change_24h']:.1f}%")
        col3.metric("BNB", f"${crypto_live['BNB']['usd']:,.0f}", 
                   delta=f"{crypto_live['BNB']['change_24h']:.1f}%")
        
        col1, col2, col3 = st.columns(3)
        col1.metric("Solana SOL", f"${crypto_live['SOL']['usd']:,.0f}", 
                   delta=f"{crypto_live['SOL']['change_24h']:.1f}%")
        col2.metric("XRP", f"${crypto_live['XRP']['usd']:,.2f}", 
                   delta=f"{crypto_live['XRP']['change_24h']:.1f}%")
        col3.metric("🟢 LIVE", f"Updated {datetime.now().strftime('%H:%M:%S')}", 
                   delta="30s refresh")
        
        # INR prices in smaller metrics
        st.subheader("Live Prices in INR")
        col1, col2, col3 = st.columns(3)
        col1.metric("BTC ₹", f"₹{crypto_live['BTC']['inr']:,.0f}")
        col2.metric("ETH ₹", f"₹{crypto_live['ETH']['inr']:,.0f}")
        col3.metric("BNB ₹", f"₹{crypto_live['BNB']['inr']:,.0f}")
        
        col1, col2, col3 = st.columns(3)
        col1.metric("SOL ₹", f"₹{crypto_live['SOL']['inr']:,.0f}")
        col2.metric("XRP ₹", f"₹{crypto_live['XRP']['inr']:,.2f}")
    else:
        st.warning("Failed to load live crypto prices. Check your internet connection.")
    
    # Converter section
    st.subheader("Convert → INR")
    col1, col2 = st.columns(2)
    with col1:
        amount = st.number_input("Amount", 0.0001, 10.0, 0.01, key="live_crypto_amt")
        coin = st.selectbox("Coin", ["BTC", "ETH", "BNB", "SOL", "XRP"], key="live_crypto_coin")
    
    if crypto_live and coin in crypto_live:
        usd_price = crypto_live[coin]["usd"]
        inr_price = crypto_live[coin]["inr"]
        result = amount * inr_price
        col2.metric(f"{amount} {coin}", f"₹{result:,.0f}", f"${usd_price:,.0f}")
        st.caption(f"USD→INR rate used: {inr_price/usd_price:.2f}")
    else:
        st.warning("Select a coin with live data available.")

    st.caption("Data from CoinGecko API - Aggregated from 100+ exchanges")

# === TAB 7: MONITOR ===
with tab7:
    st.subheader("Rate Monitor")
    base = st.selectbox("Base Currency", CURRENCIES, key="tab7_base")
    rates = get_rates(base)
    df = pd.DataFrame(list(rates.items()), columns=["Currency", "Rate"])
    st.dataframe(df, use_container_width=True)


st.markdown("---")
st.caption("Live Currency Converter | Developed by Shibin Oommen")


