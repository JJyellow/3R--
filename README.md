# practice1 package

This is a package called practice1. You can use
[Github-flavored Markdown](https://guides.github.com/features/mastering-markdown/)
to write your content.

## Release

Run version `0.1.0` from Docker Hub:

```bash
docker run --rm jjyellow/practice1:0.1.0 --repeat banana

banana
banana
banana
```

## Frontend configuration

Copy `.env.example` to `.env` before running Docker Compose. Compose reads `.env`
from the project directory; `.env` is ignored by Git, while `.env.example` is the
safe, shareable template.

`BACKEND_URL` depends on where the frontend runs: inside Docker Compose, use
`http://backend:8080` so it can reach the backend service by its Compose service
name. If you run the frontend directly on your host, use
`http://localhost:8080` instead. The Compose default and `.env.example` use the
container address.
