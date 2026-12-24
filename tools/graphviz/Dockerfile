# Pinned Graphviz build used to render the .dot sources in src/ to SVG.
FROM ubuntu:24.04

RUN apt-get update \
    && apt-get install -y --no-install-recommends graphviz=2.42.2-9ubuntu0.1 \
    && rm -rf /var/lib/apt/lists/*
