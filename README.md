# 🌐 IoT Telemetry Backend — FastAPI + PostgreSQL + MQTT + Docker  
![FastAPI](https://img.shields.io/badge/Backend-FastAPI-109989?style=flat&logo=fastapi&logoColor=white)
![Docker](https://img.shields.io/badge/Containerized-Docker-0db7ed?style=flat&logo=docker&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/Database-PostgreSQL-336791?style=flat&logo=postgresql&logoColor=white)
![Redis](https://img.shields.io/badge/Cache-Redis-dc382d?style=flat&logo=redis&logoColor=white)
![MQTT](https://img.shields.io/badge/Messaging-MQTT-660066?style=flat)
![Python](https://img.shields.io/badge/Python-3.11-blue?style=flat&logo=python)

A fully containerized **IoT Telemetry Backend** built with FastAPI, PostgreSQL, Redis, MQTT (Mosquitto), and Docker.  
It enables **device registration**, **real-time telemetry ingestion**, **MQTT message processing**, and exposes clean REST APIs.  
Perfect for **portfolio**, **interviews**, and **IoT development**.

---

## ⭐ Features
✔️ Device registration  
✔️ Telemetry ingestion (REST + MQTT)  
✔️ PostgreSQL database storage  
✔️ Redis ready for caching  
✔️ Organized FastAPI router structure  
✔️ Fully containerized using Docker Compose  
✔️ Interactive API documentation with Swagger UI  
✔️ Production-ready architecture  

---

## 🏗 Architecture


               ┌──────────────────────────────┐
               │  Frontend / API Client       │
               └──────────────────────────────┘
                            │ REST API
                            ▼
                 ┌────────────────────┐
                 │     FastAPI App    │
                 │ (Device + Telemetry)
                 └────────────────────┘
                     ▲          ▲
      MQTT Messages  │          │  SQLAlchemy
                     │          │
        ┌────────────────┐   ┌─────────────────┐
        │ MQTT Consumer  │   │ PostgreSQL (DB)  │
        │ Mosquitto      │   └─────────────────┘
        └────────────────┘
                     │
                     ▼
           ┌────────────────┐
           │   Redis Cache  │
           └────────────────┘

---

## 📂 Project Structure


---

# 🚀 How to Run the Project

## 1️⃣ Install Docker Desktop  
https://www.docker.com/products/docker-desktop/

## 2️⃣ Start all services  
```bash
docker compose up --build -d

---

# 🚀 How to Run the Project

## 1️⃣ Install Docker Desktop  
https://www.docker.com/products/docker-desktop/

## 2️⃣ Start all services  
```bash
docker compose up --build -d
{
  "name": "Temp Sensor",
  "device_id": "device-001",
  "meta": { "location": "Room 1" }
}
{
  "id": 1,
  "name": "Temp Sensor",
  "device_id": "device-001",
  "meta": { "location": "Room 1" }
}
{
  "device_id": "device-001",
  "payload": {
    "temp": 72,
    "humidity": 40
  }
}
{
  "id": 1,
  "device_id": "device-001",
  "payload": { "temp": 72, "humidity": 40 },
  "timestamp": "2025-11-29T10:12:00"
}
docker compose exec mqtt sh -c \
'mosquitto_pub -h localhost -t "devices/device-001/telemetry" -m "{\"temp\":88,\"humidity\":33}"'
docker compose logs backend --tail=50
MQTT connected
Ingested telemetry for device-001
