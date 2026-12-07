def evaluate_system_health(cpu_usage: float, memory_usage: float) -> str:
    if not (0 <= cpu_usage <= 100) or not (0 <= memory_usage <= 100):
        raise ValueError("Usage metrics must be between 0 and 100")

    if cpu_usage >= 85.0 or memory_usage >= 90.0:
        return "CRITICAL"
    if cpu_usage >= 70.0 or memory_usage >= 75.0:
        return "WARNING"
    return "HEALTHY"


if __name__ == "__main__":
    print(f"Server Status: {evaluate_system_health(45.0, 60.0)}")
