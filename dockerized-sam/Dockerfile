# FROM python:3.8-alpine3.20
# FROM amazon/aws-sam-cli-emulation-image-python3.8
FROM python:3.8-slim-bookworm

COPY ./entrypoint.sh /usr/local/share
RUN chmod u+x /usr/local/share/entrypoint.sh
# RUN apk update && \
#     apk upgrade && \
#     apk add bash && \
#     apk add --no-cache --virtual build-deps build-base gcc libffi-dev docker-cli && \
#     pip install aws-sam-cli==1.121.0 && \
#     apk del build-deps
RUN apt update && \
    apt upgrade -y && \
    apt install -y curl apt-utils gcc libffi-dev && \
    curl -fsSL https://get.docker.com -o get-docker.sh && \
    sh ./get-docker.sh && \
    pip install aws-sam-cli==1.121.0

WORKDIR /app

EXPOSE 3000
ENTRYPOINT ["/usr/local/share/entrypoint.sh"]