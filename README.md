# FastAPI URL Shortener

[LIVE Demo](https://shortenurl.fly.dev/)
___
![preview](./demo/preview.gif)

## Stack

- Python 3.11+
- FastAPI
- Poetry
- Docker
- DynamoDB (DDB)

![schema](./demo/schema.svg)

## Prerequisites

- [mise](https://mise.jdx.dev/getting-started.html): installs the tool versions pinned in `mise.toml`
  (Python, Poetry, Node, pnpm, AWS CLI) and activates the project's `.venv`
- Docker: runs local DynamoDB and renders the PlantUML schema

## Backend development

1. Clone the repository:

    ```shell
    git clone git@github.com:peacefulseeker/fastapi-url-shortener.git ./local-project-dir
    cd ./local-project-dir
    ```

2. Install tools and dependencies:

    ```shell
    mise trust && mise install
    poetry install
    ```

    mise creates and activates `./.venv`, and `poetry.toml` makes Poetry install into it.
    If you don't use mise shell activation, run `deactivate` first so Poetry does not
    install into a venv left active from another project.

3. Create the local env file and adjust it if needed:

    ```shell
    cp app/.env.example app/.env
    ```

4. Run the dockerized services (local DDB instance and DDB admin at <http://localhost:8001>):

    ```shell
    docker compose up -d --build
    ```

5. Create the DDB table (the local instance must be running):

    ```shell
    make create-ddb-table-local
    ```

6. Run the FastAPI app in dev mode:

    ```shell
    make dev
    ```

7. Run tests and linters:

    ```shell
    make test
    make lint
    ```

## Frontend development

```shell
cd ./frontend
pnpm install
pnpm dev # proxies API calls to locally running backend (http://localhost:8000 atm.)
```

## PlantUML schema generation

After editing `demo/schema.puml`, regenerate `demo/schema.svg` (uses the `plantuml/plantuml` Docker image):

```shell
make schema
```
