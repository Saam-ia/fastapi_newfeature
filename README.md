# FastAPI Template
This is a template for a FastAPI project.

## How to use this template

### Create a new repository from this template

1. Click on the `Use this template` button
2. Enter the repository name
3. Click on the `Create repository from template` button
4. Clone the repository
5. Change the remote url to your repository
6. Push the changes to your repository
7. Start coding


### Working with the project

#### Setup pre-commit hooks (One time setup)

```bash
pip install ruff pre-commit
pre-commit install
```


#### Run the project

```bash
docker-compose up -d --build
```
This will build the docker image and run the project in the background.

#### Look at the logs

```bash
docker-compose logs -f
```
This will show the logs from the docker containers.

#### Stop the project

```bash
docker-compose down
```
