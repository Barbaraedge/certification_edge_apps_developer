# Barbara Certified Edge Apps Developer: lab starter

Starter application for the lab of the Barbara certification course **Edge Apps
Developer** (Level 2). `mqtt_logger` subscribes to an MQTT topic and appends
every message to a log file. In the starter, the broker, the topic and the log
path are hardcoded: in the lab you make the application configurable the Barbara
way (Global Secrets, App Config, persistent folder, resource limits), package it
and deploy it next to the Marketplace MQTT Broker.

Related Academy articles: <https://academy.barbara.tech/developers/app-development-tutorial/>.

## Contents

| Folder | What it holds |
|---|---|
| `mqtt_logger/` | `docker-compose.yaml` and `imageSource/` (Dockerfile and Python source) of the starter |

To package it, create a ZIP archive with `docker-compose.yaml` at its root:

```bash
cd mqtt_logger
zip -r mqtt_logger.zip docker-compose.yaml imageSource
```

## License

Apache-2.0, see `LICENSE`.
