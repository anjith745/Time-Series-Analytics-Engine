
import sys
import json

series = []
results = []

input_data = sys.stdin.read()

for line in input_data.splitlines():

    if not line.strip():
        continue

    parts = line.split()
    cmd = parts[0]

    # Module 1: Data Ingestion
    if cmd == "INSERT":
        ts = int(parts[1])
        val = float(parts[2])

        series.append({"t": ts, "v": val})
        series.sort(key=lambda item: item["t"])

        results.append({
            "status": "ok",
            "timestamp": ts
        })

    # Module 2: Range Querying
    elif cmd == "QUERY":
        start = int(parts[1])
        end = int(parts[2])

        matches = [
            item["v"] for item in series
            if start <= item["t"] <= end
        ]

        results.append({"values": matches})

    # Module 3: Average Calculation
    elif cmd == "AVG":
        start = int(parts[1])
        end = int(parts[2])

        values = [
            item["v"] for item in series
            if start <= item["t"] <= end
        ]

        avg_val = sum(values) / len(values) if values else 0.0

        results.append({"avg": avg_val})

    # Module 4: Minimum and Maximum
    elif cmd == "EXTREMES":
        start = int(parts[1])
        end = int(parts[2])

        values = [
            item["v"] for item in series
            if start <= item["t"] <= end
        ]

        results.append({
            "min": min(values) if values else None,
            "max": max(values) if values else None
        })

    # Module 5: Export Analytics JSON
    elif cmd == "EXPORT":
        values = [item["v"] for item in series]

        results.append({
            "data": series.copy(),
            "count": len(series),
            "average": sum(values) / len(values) if values else 0.0,
            "min": min(values) if values else None,
            "max": max(values) if values else None
        })

    else:
        results.append({"error": "Invalid command"})

print(json.dumps(results, indent=4))
