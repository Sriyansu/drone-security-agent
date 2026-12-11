
def detect_suspicious_activity(events, threshold=3):

    alerts = []
    consecutive_person_frames = []

    for event in events:

        # Check whether a person is at the main gate
        person_detected = (
            "person" in event["objects"]
            and event["location"] == "main_gate"
        )

        if person_detected:

            consecutive_person_frames.append(event)

        else:

            # Check whether the previous sequence
            # meets our alert threshold
            if len(consecutive_person_frames) >= threshold:

                alert = {
                    "alert_type": "Prolonged Person Presence",
                    "severity": "Medium",
                    "location": "main_gate",
                    "start_time": consecutive_person_frames[0]["timestamp"],
                    "end_time": consecutive_person_frames[-1]["timestamp"],
                    "frames_detected": len(consecutive_person_frames),
                    "reason": "Person detected near the main gate in consecutive frames."
                }

                alerts.append(alert)

            # Start a fresh sequence
            consecutive_person_frames = []

    # Check the final sequence too
    if len(consecutive_person_frames) >= threshold:

        alert = {
            "alert_type": "Prolonged Person Presence",
            "severity": "Medium",
            "location": "main_gate",
            "start_time": consecutive_person_frames[0]["timestamp"],
            "end_time": consecutive_person_frames[-1]["timestamp"],
            "frames_detected": len(consecutive_person_frames),
            "reason": "Person detected near the main gate in consecutive frames."
        }

        alerts.append(alert)

    return alerts
