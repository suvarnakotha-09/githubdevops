# End-to-End CI/CD and GitOps on Kubernetes

[![CI](https://github.com/suvarnakotha-09/githubdevops/actions/workflows/ci.yml/badge.svg)](https://github.com/suvarnakotha-09/githubdevops/actions/workflows/ci.yml)

A small Python service, delivered through a full pipeline: every push to `main`
is tested, built into a container image, scanned, published, and deployed to
Kubernetes by Argo CD, with centralized logs in Elasticsearch/Kibana.

## Architecture

```mermaid
flowchart LR
    Dev[Developer] -->|git push| GH[GitHub repo]
    GH --> CI[GitHub Actions]
    CI -->|test + helm lint| CI
    CI -->|build, Trivy scan, push| GHCR[(GHCR image registry)]
    CI -->|commit new image tag| GH
    GH -->|watches webapp/ chart| Argo[Argo CD]
    Argo -->|sync| K8s[Kubernetes: kind cluster]
    GHCR -->|pull image| K8s
    K8s -->|container logs| FB[Filebeat]
    FB --> ES[(Elasticsearch)]
    ES --> KB[Kibana]
```

## Stack

| Area | Tools |
|---|---|
| App | Python (stdlib HTTP server), unit tests |
| Container | Docker, non-root user, GHCR |
| CI | GitHub Actions: test, Helm lint, build, Trivy scan, publish |
| Packaging | Helm chart with dev/prod values, probes, resource limits |
| CD | Argo CD (auto-sync, self-heal, prune) |
| Logging | Filebeat, Elasticsearch, Kibana |
| Monitoring | Prometheus, Grafana (kube-prometheus-stack), alert rules defined |
| Cluster | kind (1 control plane, 2 workers) |

## How a change reaches the cluster

1. Push to `main`.
2. Unit tests and Helm lint run in parallel; the image build waits for both.
3. The image is tagged `sha-<commit>`, scanned with Trivy, and pushed to GHCR.
4. A CI job commits the new tag into `webapp/values.yaml`.
5. Argo CD detects the Git change and rolls the Deployment forward.
6. Rollback = `git revert`; the cluster follows.

## Things I tested on purpose

- Manual `kubectl scale` is reverted by Argo CD self-heal.
- A bad image tag fails a Helm `--atomic` upgrade and rolls back automatically.
- Rollback through Git revert.
- Searching 404s across all replicas in Kibana.
- Incident drills: CrashLoopBackOff, Pending, OOMKilled, empty Service endpoints, failing readiness probe.

## Run it locally

Requires Docker, kind, kubectl, Helm.

    kind create cluster --config kind-config.yaml
    kubectl create namespace argocd
    kubectl apply -n argocd --server-side --force-conflicts \
      -f https://raw.githubusercontent.com/argoproj/argo-cd/stable/manifests/install.yaml
    kubectl apply -f argocd/application.yaml
    kubectl apply -f elk/elk.yaml

## Known limitations (lab scope)

- Elasticsearch/Kibana run without authentication, TLS, or persistent storage.
- Single environment; no staging promotion.
- Trivy reports findings but does not fail the build yet.
- Secrets are not managed (the app needs none); a real setup would use Sealed Secrets or External Secrets.

## Next improvements

- Make Trivy block on critical vulnerabilities.
- Separate dev/prod Argo CD Applications with an ApplicationSet.
- Provision the cluster with Terraform.
