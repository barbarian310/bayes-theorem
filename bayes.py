# Error-rate spike detector: 88% true positive rate, 4% false positive rate
# Latency anomaly detector: 75% true positive rate, 6% false positive rate
# Log-based anomaly detector (ML model): 65% true positive rate, 12% false positive rate (noisy but catches different failure modes)
# Synthetic health check: 97% true positive rate, 0.5% false positive rate (reliable but narrow — misses many real issues)
# Historically, a real incident happens in about 1 out of every 2,000 five-minute windows (prior ≈ 0.0005)

prior_prob = 0.0005
error_rate_spike_detector = {"true_pos" : 0.88, "false_pos" : 0.04}
latency_anomaly_detector = {"true_pos" : 0.75, "false_pos" : 0.06}
log_based_anomaly_detector = {"true_pos" : 0.65, "false_pos" : 0.12},
synthetic_health_check = {"true_pos" : 0.97, "false_pos" : 0.005}

def bayes(bGa: float, a: float, thing: list[float]):
    denominator_sum = 0
    for value in thing:
        denominator_sum += thing
    
    return((bGa)(a))/denominator_sum



#Will take a dictionary containing the names of the sensors and whether they were activated
def validity_probability(sensors: dict[str, bool]) -> float:
    validity_report = []
    for sensor in sensors:
        pass


