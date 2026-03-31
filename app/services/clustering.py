from sklearn.cluster import DBSCAN
import numpy as np

# Run clustering
def run_dbscan(reports):
    coords = np.array([[r["lat"], r["lon"]] for r in reports])

    model = DBSCAN(eps=0.01, min_samples=3)
    labels = model.fit_predict(coords)

    return labels


def create_events(reports, labels):
    events = []

    unique_labels = set(labels)

    for label in unique_labels:
        if label == -1:
            continue  # skip noise

        cluster_points = [
            reports[i] for i in range(len(reports)) if labels[i] == label
        ]

        if len(cluster_points) < 3:
            continue  # ignore weak clusters

        avg_lat = sum(p["lat"] for p in cluster_points) / len(cluster_points)
        avg_lon = sum(p["lon"] for p in cluster_points) / len(cluster_points)

        event = {
            "lat": avg_lat,
            "lon": avg_lon,
            "confidence": round(len(cluster_points) / 10, 2),
            "reports": len(cluster_points)
        }

        events.append(event)

    return events