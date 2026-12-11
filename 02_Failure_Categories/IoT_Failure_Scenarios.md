# IoT-Specific Failure Scenarios

## Sensor noise
A noisy sample may create a false alert or hide a real event. Validate physical ranges, units, calibration metadata and quality flags. Consider filtering or redundant sensors where appropriate, but do not smooth away genuine rapid changes. Test false alarms and missed events.

## Network delay and stale data
MQTT messages may arrive late, duplicated or out of order. Record event time, ingestion time, sequence number and device identity. Define freshness and clock-skew policies. Test delayed, reordered, duplicated and missing messages.

## Device unavailability
A disconnected device may not receive a command. Distinguish broker acceptance, device delivery and confirmed physical state. Test offline devices, intermittent connectivity, partial acknowledgements and recovery.

## MQTT considerations
Topic authorization, QoS and duplicate delivery, retained stale messages, Last Will/offline detection, reconnect storms, payload schema versions and broker availability.

## Safety
Use simulated devices or an isolated lab rig. Apply bounded commands, interlocks, independent safety controls and human authorization appropriate to risk. An LLM must not be the sole safety controller.

Metrics (canonical IDs in `04_Evaluation_Framework/Testing_Metrics.md`): `stale_data_rejection_rate`, `false_alarm_rate`, `anomaly_detection_precision`, `device_availability_detection_rate`, `command_confirmation_rate`, `duplicate_telemetry_rejection_rate`, sensor-quality violations, heartbeat age, and command acknowledgement latency.
