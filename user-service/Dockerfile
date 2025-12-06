#################################################################################
#### Tooling ###
#################################################################################
FROM python:3.11-slim AS tooling
RUN apt-get update && apt-get --no-install-recommends install -y wget && apt-get clean && \
    rm -rf /var/lib/apt/lists/* && \
    useradd -ms /bin/bash issm

WORKDIR /home/issm
USER issm

#################################################################################
#### Build and Test ###
#################################################################################

FROM tooling AS build
USER issm

COPY --chown=issm:issm ./issm-api-common/setup.py /home/issm/app/issm-api-common/setup.py
RUN pip3 install -e /home/issm/app/issm-api-common/

COPY --chown=issm:issm ./issm-database-common/setup.py /home/issm/app/issm-database-common/setup.py
RUN pip3 install -e /home/issm/app/issm-database-common/

COPY --chown=issm:issm ./user-service/setup.py /home/issm/app/user-service/setup.py
RUN pip3 install -e /home/issm/app/user-service/

COPY --chown=issm:issm ./issm-api-common /home/issm/app/issm-api-common
COPY --chown=issm:issm ./issm-database-common /home/issm/app/issm-database-common
COPY --chown=issm:issm ./user-service /home/issm/app/user-service

# Run Ruff linter and formatter
#COPY ruff.toml $HOME
#RUN #python -m ruff check "$HOME/app" && \
##    python -m ruff format --check "$HOME/app"

#################################################################################
#### Deliverable ###
#################################################################################
FROM build AS user-service
USER issm

ENTRYPOINT ["/bin/bash", "/home/issm/app/user-service/user_service/run_server.sh"]