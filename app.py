
import streamlit as st

from agent.security_agent import (
    answer_question,
    get_security_alerts
)

from database.frame_index import (
    get_all_objects,
    search_by_time
)

# Configure dashboard
st.set_page_config(
    page_title="Drone Security Analyst",
    page_icon="🚁",
    layout="wide"
)

st.title("🚁 Drone Security Analyst Agent")

st.write(
    "AI-powered property monitoring "
    "and security analysis system."
)

# System metrics
st.subheader("System Status")

objects = get_all_objects()
alerts = get_security_alerts()
events = search_by_time("00:00", "23:59")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Frames Processed", len(events))

with col2:
    st.metric("Objects Detected", len(objects))

with col3:
    st.metric("Security Alerts", len(alerts))

# Security alerts
st.divider()
st.subheader("🚨 Security Alerts")

if alerts:
    for alert in alerts:
        with st.expander(
            f"{alert['alert_type']} - {alert['severity']}"
        ):
            st.write("Location:", alert["location"])
            st.write("Start:", alert["start_time"])
            st.write("End:", alert["end_time"])
            st.write("Reason:", alert["reason"])
else:
    st.success("No suspicious activities detected.")

# AI assistant
st.divider()
st.subheader("🤖 Ask Your Drone Security Agent")

question = st.text_input(
    "Ask a question about drone activity:",
    placeholder="Were there any security alerts?"
)

if st.button("Ask Agent"):

    if question.strip():
        response = answer_question(question)

        st.write("### Agent Response")
        st.info(response)
    else:
        st.warning("Please enter a question.")

# Activity logs
st.divider()
st.subheader("📋 Drone Activity Logs")

if events:
    for event in events:
        with st.expander(
            f"Frame {event[0]} - {event[1]}"
        ):
            st.write("Timestamp:", event[0])
            st.write("Location:", event[1])
            st.write("Altitude:", event[2])
            st.write("Description:", event[3])
else:
    st.info("No drone activity logs available.")

st.success("Drone monitoring dashboard is running.")
