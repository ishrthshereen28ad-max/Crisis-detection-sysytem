print("RUNNING DBSCAN TEST")

from app.services.data_generator import generate_dataset
from app.services.clustering import run_dbscan, create_events

# Generate reports
reports = generate_dataset()

print("TOTAL REPORTS:", len(reports))

# Run clustering
labels = run_dbscan(reports)

print("LABELS:", labels)

# Create events
events = create_events(reports, labels)

print("\n--- EVENTS DETECTED ---\n")

for event in events:
    print(event)