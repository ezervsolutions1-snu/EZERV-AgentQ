# 6. MQTT and IoT simulation

## MVP
Run Eclipse Mosquitto locally. Implement virtual devices and test clients in Python with Eclipse Paho MQTT.

Example topics:
- `agentq/{env}/{device}/telemetry`
- `agentq/{env}/{device}/state`
- `agentq/{env}/{device}/command`
- `agentq/{env}/{device}/availability`

Example telemetry:
```json
{"device_id":"sensor-001","sequence":12,"timestamp":"ISO-8601","temperature_c":24.6,"humidity_pct":51.2}
```

## Virtual-device profile
Define identity/topic prefix, schema, interval, deterministic seed, clock, nominal ranges, command behavior and fault profile. A fixed seed and injected/virtual clock should reproduce the same message sequence.

## Test scenarios
- Nominal telemetry: schema and sequence valid.
- Threshold alert: expected alert within deadline.
- Missing message: timeout reported.
- Duplicate message: deduplicate or explicitly flag.
- Out-of-order message: behavior follows contract.
- Malformed payload: validation failure captured.
- Broker disconnect: reconnect behavior recorded.
- Retained state: new subscriber receives retained message.
- Last Will: availability transition observed.

Test QoS 0/1/2 separately. MQTT delivery QoS does not guarantee exactly-once business processing; application idempotency still needs testing.

Start with virtual devices and a local broker. Do not target production brokers or physical actuators by default; future hardware-in-loop requires explicit allowlisting and approval.
