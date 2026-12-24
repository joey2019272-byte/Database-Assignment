
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("benchmark_results.csv")

summary = df.groupby(
    ["database", "strategy", "workload"]
)["avg_response_ms"].mean().reset_index()

for workload in ["Read-intensive", "Write-intensive", "Mixed"]:
    data = summary[summary["workload"] == workload]

    pivot = data.pivot(
        index="strategy",
        columns="database",
        values="avg_response_ms"
    )

    pivot = pivot.reindex(
        ["Baseline", "Static", "Workload-aware"]
    )

    pivot.plot(kind="bar", figsize=(9, 5))

    plt.title("Average Response Time - " + workload)
    plt.xlabel("Indexing Strategy")
    plt.ylabel("Average Response Time (ms)")
    plt.xticks(rotation=0)
    plt.legend(title="Database")
    plt.tight_layout()

    plt.savefig(
        "Response_Time_" + workload + ".png",
        dpi=300
    )

    plt.close()

print("All response-time charts saved successfully!")

