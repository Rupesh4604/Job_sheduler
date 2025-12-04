# Distributed Job Scheduling Platform

## 1. Redis Configuration (GCP Cloud Memorystore)

### Redis Persistence

Enable **RDB snapshots** in GCP Cloud Memorystore to ensure message durability.
This prevents loss of queued messages if the Redis instance is restarted.

### Serialization Format

The system uses **Msgpack** for binary serialization instead of JSON.
**Benefits:**

- Approximately **40% reduction** in payload size.
- Higher network throughput.
- Lower CPU overhead on both client and server.

### Connection Pooling

The application relies on **redis-py connection pooling** to avoid the overhead of repeatedly opening and closing TCP sockets.
This reduces latency and improves throughput under high concurrency.

---

## 2. Celery Worker Optimization

### Worker Prefetching

Configure:

```
worker_prefetch_multiplier = 1
```

This prevents workers from pre-fetching large batches of tasks (e.g., 100 at once).
**Note:** This is critical for long-running tasks to avoid head-of-line blocking and ensures fair distribution across workers.

---

## 3. High Availability on Kubernetes

### Pod Disruption Budget (PDB)

Use the following Pod Disruption Budget to ensure your FastAPI deployment maintains availability during upgrades or node drains:

```yaml
apiVersion: policy/v1
kind: PodDisruptionBudget
metadata:
  name: api-pdb
spec:
  minAvailable: 2
  selector:
    matchLabels:
      app: fastapi
```

**Purpose:** Prevents Kubernetes from evicting all API pods concurrently, maintaining service uptime during disruptions.

---

## 4. Running the System

### Local Development

Use Docker Compose to replicate the core service architecture:

```
docker compose up --build
```

Ensure your Compose configuration mirrors your Kubernetes services for consistent behavior across environments.

### Provisioning GKE

Create a **GKE Standard** or **Autopilot** cluster as your deployment target.

### Install KEDA

Deploy KEDA for event-driven autoscaling:

```
helm install keda kedacore/keda
```

### Production Deployment

Deploy the services using:

```
kubectl apply -f k8s/
```

Or integrate the deployment through **Cloud Build** pipelines.
