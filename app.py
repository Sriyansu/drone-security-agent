
import streamlit as st

from data.simulated_data import video_frames
from data.telemetry import telemetry_data

from agent.event_processor import combine_frame_with_telemetry

from agent.security_agent import (
    answer_question,
    get_security_alerts
)

from database.frame_index import (
    initialize_database,
    index_events,
    get_all_objects,
    search_by_time
)


# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Drone Security Analyst",
    page_icon="🚁",
    layout="wide"
)


# ==========================================
# 2. INITIALIZE AND INDEX DRONE DATA
# ==========================================

@st.cache_resource
def load_drone_data():

    # Initialize SQLite database
    initialize_database()

    # Combine video frames and telemetry
    events = combine_frame_with_telemetry(
        video_frames,
        telemetry_data
    )

    # Store events in SQLite
    index_events(events)

    return events


try:

    with st.spinner("Initializing Drone Security System..."):
        events_data = load_drone_data()

except Exception as e:

    st.error(f"Database initialization failed: {e}")
    st.stop()


# ==========================================
# 3. DASHBOARD HEADER
# ==========================================

st.title("🚁 Drone Security Analyst Agent")

st.write(
    "AI-powered property monitoring "
    "and security analysis system."
)

st.caption("System Status: Operational")


# ==========================================
# 4. RETRIEVE DATABASE INFORMATION
# ==========================================

objects = get_all_objects()

events = search_by_time("00:00", "23:59")

alerts = get_security_alerts()


# ==========================================
# 5. SYSTEM METRICS
# ==========================================

st.subheader("📊 System Status")

col1, col2, col3 = st.columns(3)

with col1:

    st.metric(
        "Frames Processed",
        len(events)
    )

with col2:

    st.metric(
        "Unique Object Types",
        len(objects)
    )

with col3:

    st.metric(
        "Security Alerts",
        len(alerts)
    )


# ==========================================
# 6. DETECTED OBJECTS
# ==========================================

st.divider()

st.subheader("🎯 Detected Objects")

if objects:

    st.write(", ".join(objects))

else:

    st.info("No objects detected.")


# ==========================================
# 7. SECURITY ALERTS
# ==========================================

st.divider()

st.subheader("🚨 Security Alerts")

if alerts:

    for alert in alerts:

        with st.expander(
            f"{alert['alert_type']} - {alert['severity']}"
        ):

            st.write("Location:", alert["location"])

            st.write("Start Time:", alert["start_time"])

            st.write("End Time:", alert["end_time"])

            st.write("Reason:", alert["reason"])

            st.write(
                "Frames Detected:",
                alert["frames_detected"]
            )

else:

    st.success("No suspicious activities detected.")


# ==========================================
# 8. AI SECURITY ASSISTANT
# ==========================================

st.divider()

st.subheader("🤖 Ask Your Drone Security Agent")

question = st.text_input(
    "Ask a question about drone activity:",
    placeholder="Were there any security alerts?"
)

if st.button("Ask Agent", use_container_width=True):

    if question.strip():

        with st.spinner("Analyzing drone activity..."):

            try:

                response = answer_question(question)

                st.markdown("### Agent Response")

                st.info(response)

            except Exception as e:

                st.error(f"AI Agent Error: {e}")

    else:

        st.warning("Please enter a question.")


# ==========================================
# 9. DRONE ACTIVITY LOGS
# ==========================================

st.divider()

st.subheader("📋 Drone Activity Logs")

if events:

    for event in events:

        with st.expander(
            f"Frame {event[0]} - {event[1]}"
        ):

            st.write("Timestamp:", event[0])

            st.write("Location:", event[1])

            st.write("Altitude:", event[2], "m")

            st.write("Description:", event[3])

else:

    st.info("No drone activity logs available.")


# ==========================================
# 10. FOOTER
# ==========================================

st.divider()

st.success("Drone Security Monitoring Dashboard is running.")

st.caption("Drone Security Analyst Agent | AI-Powered Monitoring")
