
def combine_frame_with_telemetry(video_frames, telemetry_data):

    telemetry_lookup = {}

    for telemetry in telemetry_data:
        timestamp = telemetry["timestamp"]
        telemetry_lookup[timestamp] = telemetry

    processed_events = []

    for frame in video_frames:

        timestamp = frame["timestamp"]

        telemetry = telemetry_lookup.get(timestamp)

        if telemetry is None:
            raise ValueError(f"No telemetry found for {timestamp}")

        event = {
            **frame,
            "latitude": telemetry["latitude"],
            "longitude": telemetry["longitude"],
            "altitude": telemetry["altitude"]
        }

        processed_events.append(event)

    return processed_events
