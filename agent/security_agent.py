
import re

from agent.llm_engine import generate_response

from data.simulated_data import video_frames
from data.telemetry import telemetry_data

from agent.event_processor import combine_frame_with_telemetry
from alerts.alert_engine import detect_suspicious_activity

from database.frame_index import (
    search_by_object,
    search_by_time,
    get_all_objects
)


# ==========================================
# 1. Retrieve Security Alerts
# ==========================================

def get_security_alerts():

    # Combine drone video events and telemetry
    events = combine_frame_with_telemetry(
        video_frames,
        telemetry_data
    )

    # Detect suspicious activities
    security_alerts = detect_suspicious_activity(events)

    return security_alerts


# ==========================================
# 2. Format Event Results
# ==========================================

def format_events(results):

    if not results:
        return "No events found."

    response = f"Found {len(results)} events:\n"

    for event in results:

        timestamp, location, altitude, description = event

        response += (
            f"\nTime: {timestamp}"
            f"\nLocation: {location}"
            f"\nAltitude: {altitude} m"
            f"\nActivity: {description}\n"
            f"{'-' * 35}\n"
        )

    return response


# ==========================================
# 3. AI Security Agent
# ==========================================

def answer_question(question):

    original_question = question.strip()
    question = original_question.lower()

    print("\n🤖 DRONE SECURITY AI AGENT")
    print("-" * 35)

    # --------------------------------------
    # 1. Retrieve all detected objects
    # --------------------------------------

    if "what objects" in question or "all objects" in question:

        objects = get_all_objects()

        if not objects:
            return "No objects have been detected."

        context = f"""
        Detected objects in the drone footage:

        {objects}
        """

        return generate_response(original_question, context)

    # --------------------------------------
    # 2. Search using a time range
    # --------------------------------------

    time_match = re.search(
        r"(\d{2}:\d{2})\s+to\s+(\d{2}:\d{2})",
        question
    )

    if time_match:

        start_time = time_match.group(1)
        end_time = time_match.group(2)

        results = search_by_time(
            start_time,
            end_time
        )

        if not results:
            return "No events found in this time range."

        context = format_events(results)

        return generate_response(original_question, context)

    # --------------------------------------
    # 3. Search security alerts
    # --------------------------------------

    if "alert" in question or "suspicious" in question:

        alerts = get_security_alerts()

        if not alerts:
            return "No suspicious activities detected."

        context = f"""
        Security alerts detected by the alert engine:

        {alerts}
        """

        return generate_response(original_question, context)

    # --------------------------------------
    # 4. Search for a particular object
    # --------------------------------------

    objects = get_all_objects()

    for obj in objects:

        if obj.lower() in question:

            results = search_by_object(obj)

            if not results:
                return f"No events found for {obj}."

            context = f"""
            Object detected: {obj}

            Activity report:

            {format_events(results)}
            """

            return generate_response(original_question, context)

    # --------------------------------------
    # 5. General questions using drone data
    # --------------------------------------

    # Retrieve events associated with detected objects
    all_objects = get_all_objects()

    all_events = []

    for obj in all_objects:

        results = search_by_object(obj)

        all_events.extend(results)

    # Remove duplicate events
    all_events = list(dict.fromkeys(all_events))

    # Retrieve security alerts
    alerts = get_security_alerts()

    context = f"""
    DRONE MONITORING INFORMATION

    Detected objects:
    {all_objects}

    Drone activity events:
    {format_events(all_events)}

    Security alerts:
    {alerts}

    Use only the information provided above.
    Do not invent events or security incidents.
    """

    return generate_response(original_question, context)


# ==========================================
# 4. Run the AI Agent
# ==========================================

if __name__ == "__main__":

    print("\n🚁 DRONE SECURITY ANALYST")
    print("=" * 40)

    print("Powered by Ollama + Qwen 2.5:3B")
    print("Type 'exit' to stop.")

    while True:

        question = input("\nAsk your security agent: ")

        if question.lower().strip() == "exit":

            print("\nAgent stopped.")
            break

        if not question.strip():
            print("Please enter a question.")
            continue

        try:

            response = answer_question(question)

            print("\n🤖 Agent Response:")
            print("-" * 40)
            print(response)

        except Exception as e:

            print(f"\nError generating response: {e}")
