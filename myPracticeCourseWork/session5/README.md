# Session 5 – Apache container

Reconstructed with ChatGPT assistance from the [COM511 Apache example](../../sessions/session5/vagrant-examples/example5_1/docker-examples/docker-apache/Dockerfile). This version adds a recognisable test page and removes cached package lists. It has not been built or run. Figure H1 in the report covers a separate Ubuntu shell container.

From this folder with Docker running, build and start the test server.

```sh
docker build -t com511-apache:lab .
docker run --rm -d --name com511-web -p 127.0.0.1:8080:80 com511-apache:lab
curl -i http://127.0.0.1:8080/
docker stop com511-web
```

Check for HTTP 200 and the text “COM511 Apache test page”. Record the actual result in the [journal](../personal_journal/sessions/session5.md).
