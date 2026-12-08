#!/bin/sh
# Assemble and deploy the production marketing site without exposing the
# repository root as the Cloudflare Pages artifact.
# Usage: sh tools/deploy-site.sh --branch=main
set -eu

project_root=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
release_dir=$(mktemp -d "${TMPDIR:-/tmp}/tib-marketing-release.XXXXXX")

cleanup() {
  rm -rf -- "$release_dir"
}
trap cleanup EXIT HUP INT TERM

sh "$project_root/tools/package-site.sh" "$release_dir"

if [ ! -s "$release_dir/index.html" ]; then
  echo "Packaged release is missing index.html; deployment refused." >&2
  exit 1
fi

if ! cmp -s "$project_root/index-v2.html" "$release_dir/index.html"; then
  echo "Packaged homepage does not match index-v2.html; deployment refused." >&2
  exit 1
fi

cd "$project_root"
npx wrangler pages deploy "$release_dir" --project-name=tib-marketing "$@"
