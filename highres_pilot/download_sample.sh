#!/bin/sh
# Download the 6 native full-resolution Yale Beinecke MS 408 sample scans used by the high-res pilot.
# Images (c) Yale University, Beinecke Rare Book and Manuscript Library; not redistributed in this repository.
# IIIF manifest: https://collections.library.yale.edu/manifests/2002046
set -e
cd "$(dirname "$0")"
mkdir -p images
cd images
for p in f1r:1006076 f1v:1006077 f56v:1006185 f75r:1006208 f75v:1006209 f103r:1006254; do
  n=${p%%:*}; id=${p##*:}
  curl -sL "https://collections.library.yale.edu/iiif/2/$id/info.json" -o ${n}_info.json
  curl -sL -w "$n %{http_code} %{size_download} %{content_type}\n" "https://collections.library.yale.edu/iiif/2/$id/full/full/0/default.jpg" -o ${n}_full.jpg
done
sha256sum *_full.jpg
