#!/usr/bin/env bash
# Bluesky API 的 curl 示例：所有能力都发到同一个地址，只换 action 和 params。
# curl examples for the Bluesky API: every capability uses the same URL; only action and params change.
#
#   export EVERYINFRA_API_KEY=<your API key>
#   bash examples/curl.sh profile bsky.app         # 完整 handle / a full handle
#   bash examples/curl.sh user_posts bsky.app
#   bash examples/curl.sh followers bsky.app
#   bash examples/curl.sh search_people journalist # 关键词 / a keyword
set -euo pipefail
: "${EVERYINFRA_API_KEY:?Set EVERYINFRA_API_KEY first: https://everyinfra.com/docs#quickstart}"
action=${1:?"usage: bash examples/curl.sh <profile|user_posts|followers|search_people> <value>"}
value=${2:?"value: a handle or a keyword"}

case "$action" in
  profile | user_posts | followers) params="{\"username\":\"$value\"}" ;;
  search_people)                    params="{\"keyword\":\"$value\"}" ;;
  *) echo "unknown action: $action (use profile, user_posts, followers or search_people)" >&2; exit 2 ;;
esac

curl -sS -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d "{\"platform\":\"bluesky\",\"action\":\"$action\",\"params\":$params}"
echo
