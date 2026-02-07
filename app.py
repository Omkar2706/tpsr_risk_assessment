import streamlit as st
import pandas as pd

st.set_page_config(page_title="TPSR - Vendor Risk Assessment", layout="wide")

st.title("🛡 Third-Party Security Risk Assessment (TPSR-Lite)")
st.write("A simple tool to evaluate vendor inherent risk based on security parameters.")

st.sidebar.header("Vendor Information")

vendor_name = st.sidebar.text_input("Vendor Name")
data_sensitivity = st.sidebar.selectbox("Data Sensitivity", ["Low", "Medium", "High"])
access_level = st.sidebar.selectbox("Access Level", ["No Access", "Limited Access", "Full Access"])
compliance = st.sidebar.multiselect(
    "Compliance Certifications",
    ["ISO 27001", "SOC2", "GDPR", "PCI-DSS"]
)
incident_history = st.sidebar.selectbox("Past Security Incidents", ["None", "Minor", "Major"])
service_criticality = st.sidebar.selectbox("Service Criticality", ["Low", "Medium", "High"])

if st.sidebar.button("Evaluate Risk"):
    
    score = 0

    if data_sensitivity == "High": score += 40
    elif data_sensitivity == "Medium": score += 25
    else: score += 10

    if access_level == "Full Access": score += 30
    elif access_level == "Limited Access": score += 15

    if "ISO 27001" not in compliance: score += 10
    if "SOC2" not in compliance: score += 10

    if incident_history == "Major": score += 25
    elif incident_history == "Minor": score += 10

    if service_criticality == "High": score += 30
    elif service_criticality == "Medium": score += 15

    if score >= 100:
        risk_level = "🚨 High Risk"
        color = "red"
    elif score >= 60:
        risk_level = "🟠 Medium Risk"
        color = "orange"
    else:
        risk_level = "🟢 Low Risk"
        color = "green"

    st.subheader(f"Vendor: **{vendor_name}**")
    st.markdown(f"### Risk Score: **{score}**")
    st.markdown(f"<h2 style='color:{color};'>{risk_level}</h2>", unsafe_allow_html=True)

    st.write("### 📄 Security Document Checklist")
    docs = {
        "ISO 27001": "ISO 27001" in compliance,
        "SOC2 Report": "SOC2" in compliance,
        "GDPR": "GDPR" in compliance,
        "PCI-DSS": "PCI-DSS" in compliance
    }
    st.table(pd.DataFrame(docs.items(), columns=["Document", "Provided"]))

    st.write("### 📝 Recommendations")
    if risk_level == "🚨 High Risk":
        st.error("Vendor requires strict security due diligence, full document review, and risk mitigation.")
    elif risk_level == "🟠 Medium Risk":
        st.warning("Vendor acceptable with periodic monitoring and missing documents must be submitted.")
    else:
        st.success("Vendor has low inherent risk. Approved for onboarding.")
