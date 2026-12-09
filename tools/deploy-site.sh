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

# Packaging adds only the shared responsive assets; verify the rest of the
# homepage still matches its source before permitting a hosted release.
node --input-type=module - "$project_root/index-v2.html" "$release_dir/index.html" <<'JS'
import {readFileSync} from 'node:fs';
const [source, release] = process.argv.slice(2);
const adapter = '<link rel="stylesheet" href="/assets/tib-navigation.css">\n<script defer src="/assets/tib-navigation.js"></script>\n';
if (readFileSync(release,'utf8').replace(adapter,'') !== readFileSync(source,'utf8')) {
  throw new Error('Packaged homepage does not match source; deployment refused.');
}
JS

cd "$project_root"
npx wrangler pages deploy "$release_dir" --project-name=tib-marketing "$@"
