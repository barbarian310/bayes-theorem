# bayes-theorem
A small project demonstrating the application of Bayes' Theorem to a theoretical sensor problem

The Challenge: "Probabilistic Alert Triage"
The realistic scenario:
You're on-call, and your team's monitoring system fires alerts from multiple independent detectors (error rate spikes, latency anomalies, a log-based anomaly detector, and a synthetic health check). Alert fatigue is a real problem — most individual alerts are false positives — so your team wants to build a small service that computes the actual probability an incident is real, given which detectors fired, instead of just paging on any single alert.
This is a genuine pattern used in production observability/AIOps systems (PagerDuty, Datadog, and internal tools at most large companies all do some version of this).
Setup:

Historically, a real incident happens in about 1 out of every 2,000 five-minute windows (prior ≈ 0.0005)
You have 4 detectors, each with known historical accuracy (from labeled incident postmortems):

Error-rate spike detector: 88% true positive rate, 4% false positive rate
Latency anomaly detector: 75% true positive rate, 6% false positive rate
Log-based anomaly detector (ML model): 65% true positive rate, 12% false positive rate (noisy but catches different failure modes)
Synthetic health check: 97% true positive rate, 0.5% false positive rate (reliable but narrow — misses many real issues)