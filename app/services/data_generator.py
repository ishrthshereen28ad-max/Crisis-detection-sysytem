import random
from datetime import datetime, timedelta

# Generate clustered reports (real events)
def generate_cluster(center_lat, center_lon, num_reports):
    reports = []

    for _ in range(num_reports):
        reports.append({
            "lat": center_lat + random.uniform(-0.005, 0.005),
            "lon": center_lon + random.uniform(-0.005, 0.005),
            "text": random.choice([
                "Loud explosion heard",
                "Smoke seen",
                "Blast sound",
                "Something hit nearby"
            ]),
            "timestamp": datetime.utcnow() - timedelta(seconds=random.randint(0, 120))
        })

    return reports


# Generate random noise (false reports)
def generate_noise(num_reports):
    reports = []

    for _ in range(num_reports):
        reports.append({
            "lat": random.uniform(12.5, 13.5),
            "lon": random.uniform(79.5, 80.5),
            "text": "Random message",
            "timestamp": datetime.utcnow() - timedelta(seconds=random.randint(0, 120))
        })

    return reports


# Combine everything
def generate_dataset():
    reports = []

    # Cluster 1 (event)
    reports += generate_cluster(13.0827, 80.2707, 10)

    # Cluster 2 (event)
    reports += generate_cluster(13.05, 80.25, 8)

    # Noise
    reports += generate_noise(10)

    return reports
