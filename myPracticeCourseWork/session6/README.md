# Session 6 – Two Apache services

Reconstructed with ChatGPT assistance from [COM511 example 6.1](../../sessions/session6/docker-compose-examples/example6-1/docker-compose.yaml). The build uses the adjacent Session 5 folder. Both ports are restricted to localhost. This covers the two-service design in Figure H2 only. The original screenshot does not verify this reconstruction. Runtime testing is pending.

From this folder, build the shared image first and check each instance.

```sh
docker compose config
docker compose build apache-1
docker compose up -d --pull never
docker compose ps
curl -i http://127.0.0.1:8081/
curl -i http://127.0.0.1:8082/
docker compose logs
docker compose down
```

Look for HTTP 200 and “COM511 Apache test page” on both ports. Compare the two service logs and record the actual results in the [journal](../personal_journal/sessions/session6.md). Both services share a host, so this test cannot demonstrate host failover.
