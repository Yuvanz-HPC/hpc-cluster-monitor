
import random
import time


class ComputeNode:
    def __init__(self, name):
        self.name = name
        self.status = "ONLINE"

    def collect_metrics(self):
        return {
            "node": self.name,
            "cpu_usage": round(random.uniform(5, 95), 2),
            "memory_usage": round(random.uniform(10, 90), 2),
            "disk_usage": round(random.uniform(20, 80), 2),
            "status": self.status,
            "timestamp": time.time()
        }


def create_cluster():
    return [
        ComputeNode("Node01"),
        ComputeNode("Node02"),
        ComputeNode("Node03"),
        ComputeNode("Node04")
    ]


if __name__ == "__main__":
    cluster = create_cluster()

    for node in cluster:
        print(node.collect_metrics())
