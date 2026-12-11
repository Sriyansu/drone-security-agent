
from data.simulated_data import video_frames
from data.telemetry import telemetry_data

from agent.event_processor import combine_frame_with_telemetry

events = combine_frame_with_telemetry(
    video_frames,
    telemetry_data
)

print("\nDRONE EVENT PROCESSOR")
print("---------------------")

for event in events:

    print("\nTimestamp:", event["timestamp"])
    print("Objects:", event["objects"])
    print("Location:", event["location"])
    print("Altitude:", event["altitude"])
    print("Description:", event["description"])

print("\nTotal events processed:", len(events))
