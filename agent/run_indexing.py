
from data.simulated_data import video_frames
from data.telemetry import telemetry_data

from agent.event_processor import combine_frame_with_telemetry

from database.frame_index import (
    initialize_database,
    index_events,
    search_by_object,
    search_by_time
)


# Process drone data
events = combine_frame_with_telemetry(
    video_frames,
    telemetry_data
)

# Initialize and populate database
initialize_database()
index_events(events)

print("\nDRONE FRAME INDEXING SYSTEM")
print("---------------------------")

print("\nTotal frames indexed:", len(events))


# Search by object
print("\nSearching for: van")

results = search_by_object("van")

for row in results:
    print(row)


# Search by time
print("\nSearching frames from 00:01 to 00:04")

results = search_by_time("00:01", "00:04")

for row in results:
    print(row)
