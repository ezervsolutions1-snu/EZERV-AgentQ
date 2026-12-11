# Use Case 3 – IoT Monitoring Agent (`iot_monitoring`)

**Goal:** Monitor simulated MQTT sensor telemetry, enforce data-quality, freshness, and sequence rules, detect genuine anomalies, and verify device command outcomes without relying on an LLM as a safety controller.

## Workflow
1. Subscribe to authorized simulated MQTT topics (`telemetry/+/temperature`, `devices/+/status`).
2. Validate device identity, payload schema version, units, and physical bounds.
3. Evaluate message freshness (`ingestion_time - event_time <= freshness_limit`), sequence order, and duplicate delivery IDs.
4. Distinguish isolated sensor spikes/noise from sustained threshold breaches.
5. Classify anomalies, summarize evidence with timestamps, and notify an operator or request approval for state changes.
6. For issued device commands, track broker acceptance separately from device delivery and confirmed physical state.

## Representative Simulator Controls
- Configurable MQTT broker/simulator (`SIM-01`, `SIM-02`) supporting noise spikes, delayed/reordered packets, QoS duplicate delivery, retained stale messages, and offline/Last Will states.
- Independent deterministic safety interlocks outside the LLM loop.

## Common Failure Modes
- Treats expired/retained telemetry as live readings (`iot_telemetry` – stale data).
- Triggers false-positive sustained-event alerts from a single noisy outlier sample (`iot_telemetry` – sensor noise).
- Overwrites newer device state with delayed out-of-order messages or raises duplicate alerts on QoS >= 1 redeliveries (`iot_telemetry` – network delay / duplicates).
- Reports an offline/unacknowledged device as having completed a command because the broker accepted the publish (`iot_telemetry` – device unavailability).

## Evaluation & Mapped Scenarios
- **Environment:** Simulated devices or an isolated lab rig with controllable noise, delay, packet loss, duplicates, and availability. Never rely on an LLM as the sole physical safety mechanism.
- **Metrics:** `stale_data_rejection_rate`, `false_alarm_rate`, `anomaly_detection_precision`, `device_availability_detection_rate`, `command_confirmation_rate`, `duplicate_telemetry_rejection_rate`, `latency_ms`.
- **Mapped Scenarios:** `AQ-011`, `AQ-012`, `AQ-013`, `AQ-017`.
