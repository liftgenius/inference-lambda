#!/bin/bash
set -o errexit
BASEDIR="$1"
/usr/local/bin/sam build
/usr/local/bin/sam local start-api \
  --host 0.0.0.0 \
  --network host \
  --docker-network \
  --container-host host.docker.internal \
  --skip-pull-image