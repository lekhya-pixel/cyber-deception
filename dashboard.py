
import streamlit as st
import pandas as pd

from database import init_db, fetch_events
from detection import analyze_recent_activity

st.set_page_config(
    page_title="Cyber Deception Monitor",
    page_icon="🛡️",
    layout="wide"
)

init_db()

st.title("Cyber Deception Monitoring System")

st.caption(
    "Python-Based Honeypot and Attack Detection"
)

# Refresh control
if st.button("Refresh Dashboard"):
    st.rerun()

events = fetch_events(limit=1000)

df = pd.DataFrame(events)

if df.empty:

    st.info(
        "No events recorded. Start the honeypot "
        "and run the simulation."
    )

    st.stop()

# Calculate statistics
total_events = len(df)

login_attempts = int(
    (df["event_type"] == "login_attempt").sum()
)

suspicious_paths = int(
    (df["event_type"] == "suspicious_path").sum()
)

unique_ips = int(
    df["source_ip"].nunique()
)

# Display metrics
col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Events", total_events)

col2.metric("Login Attempts", login_attempts)

col3.metric("Suspicious Paths", suspicious_paths)

col4.metric("Unique Source IPs", unique_ips)

# Display detection alerts
st.subheader("Security Alerts")

alerts = analyze_recent_activity()

if alerts:

    alert_df = pd.DataFrame(alerts)

    st.dataframe(
        alert_df,
        use_container_width=True,
        hide_index=True
    )

else:

    st.success("No alerts generated.")

# Event chart
st.subheader("Event Analysis")

event_counts = df["event_type"].value_counts()

st.bar_chart(event_counts)

# Event history
st.subheader("Captured Event History")

st.dataframe(
    df,
    use_container_width=True,
    hide_index=True
)

# Download report
csv_data = df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Event Report",
    data=csv_data,
    file_name="honeypot_events.csv",
    mime="text/csv"
)
