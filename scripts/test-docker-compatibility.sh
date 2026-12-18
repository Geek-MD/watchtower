#!/usr/bin/env bash
# Run against a disposable Docker daemon; pass the Watchtower binary as $1.
set -euo pipefail
watchtower_binary="${1:?Pass the path to a Watchtower binary}"
container_name="watchtower-compat-${RANDOM}"
network_name="${container_name}-net"
image_name="${container_name}:local"
cleanup() {
  docker rm -f "$container_name" >/dev/null 2>&1 || true
  docker network rm "$network_name" >/dev/null 2>&1 || true
  docker image rm "$image_name" "${image_name}-old" >/dev/null 2>&1 || true
}
trap cleanup EXIT

docker network create "$network_name"
printf 'FROM busybox:1.37\nLABEL revision=old\n' | docker build -t "$image_name" -
docker run -d --name "$container_name" --network "$network_name" \
  --network-alias compat-app -e COMPAT_VALUE=preserved \
  "$image_name" sleep 3600
docker tag "$image_name" "${image_name}-old"
old_id=$(docker inspect --format '{{.Id}}' "$container_name")
printf 'FROM busybox:1.37\nLABEL revision=new\n' | docker build -t "$image_name" -
expected_image=$(docker image inspect --format '{{.Id}}' "$image_name")
"$watchtower_binary" --run-once --no-pull "$container_name"
test "$(docker inspect --format '{{.Id}}' "$container_name")" != "$old_id"
test "$(docker inspect --format '{{.Image}}' "$container_name")" = "$expected_image"
test "$(docker inspect --format '{{.State.Running}}' "$container_name")" = true
docker inspect --format '{{json .Config.Env}}' "$container_name" | grep -q 'COMPAT_VALUE=preserved'
docker inspect --format '{{json .NetworkSettings.Networks}}' "$container_name" | grep -q 'compat-app'
