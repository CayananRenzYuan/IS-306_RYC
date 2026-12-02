\# Week 15 - Containerization Lab



Name: Cayanan Renz Yuan

Section: Bsis 4A



\## Purpose

A tiny Python web service packaged with Docker and described with Kubernetes manifests.



\## Run locally

1\. `python app.py`

2\. Open `http://127.0.0.1:8000/health` in a browser or run

&#x20;  `(Invoke-WebRequest -UseBasicParsing http://127.0.0.1:8000/health).Content`

3\. Press Ctrl+C to stop.



\## Docker

Docker was not installed on my computer (`docker --version` returned

"not recognized"), so I skipped `docker build` and `docker run`, as allowed

by the lab instructions.



Commands that would be used:



&#x20;   docker build -t week15-demo:1.0 .

&#x20;   docker run --rm -p 8000:8000 week15-demo:1.0



How the Dockerfile works:

\- `FROM python:3.12-alpine` starts from a small image that already has Python.

\- `WORKDIR /app` sets /app as the working folder inside the container.

\- `COPY app.py .` copies my app into the image.

\- `EXPOSE 8000` documents that the app listens on port 8000.

\- `CMD \["python", "app.py"]` is the command that starts the app when a

&#x20; container is run from the image.



\## Kubernetes files

\- `deployment.yaml`: runs 1 replica of image `week15-demo:1.0` on port 8000,

&#x20; with CPU request 50m / limit 250m and memory request 32Mi / limit 64Mi.

\- `service.yaml`: a ClusterIP Service on port 8000 (targetPort 8000) that

&#x20; selects pods labeled `app: week15-demo`.



kubectl was not installed, so I skipped `kubectl apply --dry-run=client`.



\## Tool availability

\- Python: available (3.15.2)

\- Docker: not available

\- kubectl: not available



\## Terminal evidence

Running the app and testing /health:



&#x20;   StatusCode        : 200

&#x20;   StatusDescription : OK

&#x20;   Content           : {"status": "ok", "service": "week15-demo"}



Clean output:



&#x20;   {"status": "ok", "service": "week15-demo"}



Docker check:



&#x20;   docker : The term 'docker' is not recognized as the name of a cmdlet...



kubectl check:



&#x20;   kubectl : The term 'kubectl' is not recognized as the name of a cmdlet...



\## Part E: Logic check and reflection

(a) /health should return HTTP 200 with

`{"status": "ok", "service": "week15-demo"}`, which shows the service is alive.



(b) Containers bundle the app with what it needs, so it runs the same on any

machine. They are lightweight, start quickly, and are easy to scale.



(c) An image is a read-only template of the packaged app. A running container

is a live instance created from that image.



(d) A Deployment keeps the desired number of pods running and restarts them

if they fail. A Service gives those pods a stable network address and sends

traffic to them.



(e) Requests tell Kubernetes how much CPU/memory to reserve so pods are

scheduled on suitable nodes. Limits cap usage so one app cannot starve others.

