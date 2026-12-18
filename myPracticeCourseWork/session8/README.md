# Session 8 – Manual replica scaling

[Course materials](../../sessions/session8/) · [Journal](../personal_journal/sessions/session8.md)

Reconstructed with ChatGPT assistance using the COM511 course materials and report appendices M. These files were prepared after the lab. Earlier screenshots do not validate this version. Live deployment remains untested.

This simplified exercise substitutes NGINX on port 80 for the course application on port 3000. A separate namespace and internal ClusterIP keep the exercise separate from the original LoadBalancer example. Use a disposable local cluster with the namespace com511-rebuild unused.

```sh
kubectl config current-context
kubectl apply -f lab.yaml
kubectl -n com511-rebuild rollout status deployment/k8s-demo-app
kubectl -n com511-rebuild get pods -o wide
kubectl -n com511-rebuild scale deployment/k8s-demo-app --replicas=5
kubectl -n com511-rebuild rollout status deployment/k8s-demo-app
kubectl -n com511-rebuild get pods -o wide
kubectl -n com511-rebuild port-forward service/k8s-demo-service 8080:80
```

Check http://127.0.0.1:8080/ while forwarding runs. Record ready counts, nodes and HTTP results. Stop forwarding with Ctrl+C. Restore three replicas by applying lab.yaml again. Five replicas on one node cannot survive loss of that node.
