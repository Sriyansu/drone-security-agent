
from data.simulated_data import video_frames
from data.telemetry import telemetry_data

from agent.event_processor import combine_frame_with_telemetry

from alerts.alert_engine import detect_suspicious_activity


# Step 1: Combine video and telemetry
events = combine_frame_with_telemetry(
    video_frames,
    telemetry_data
)

# Step 2: Detect suspicious activity
security_alerts = detect_suspicious_activity(events)

# Step 3: Display alerts
print("\nDRONE SECURITY ALERT SYSTEM")
print("---------------------------")

if security_alerts:

    for alert in security_alerts:

        print("\nALERT GENERATED!")

        print("Type:", alert["alert_type"])
        print("Severity:", alert["severity"])
        print("Location:", alert["location"])
        print("Start:", alert["start_time"])
        print("End:", alert["end_time"])
        print("Frames:", alert["frames_detected"])
        print("Reason:", alert["reason"])

else:

    print("No security alerts detected.")

print("\nTotal alerts:", len(security_alerts))
