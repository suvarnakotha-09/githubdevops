# 5-minute demo

1. Show the repo and architecture diagram (README).
2. Edit the version in `app/main.py` and the matching test; run `python3 -m unittest discover -s tests -v`.
3. `git commit` and `git push`; open the Actions tab and show tests, lint, build, scan, tag update.
4. `git pull`; show the bot commit that changed the image tag in `webapp/values.yaml`.
5. Open the Argo CD UI (`kubectl port-forward svc/argocd-server -n argocd 9090:443`); show Synced/Healthy and the rollout.
6. `kubectl run curl-test -n gitops-demo --rm -i --image=curlimages/curl --restart=Never -- curl -s http://webapp/`; show the new version.
7. Self-heal: `kubectl scale deploy webapp -n gitops-demo --replicas=5`; watch Argo reverse it.
8. Open Kibana Discover; search `message : "404"`.
9. Roll back: `git revert <hash>` and `git push`; show the cluster follow.
