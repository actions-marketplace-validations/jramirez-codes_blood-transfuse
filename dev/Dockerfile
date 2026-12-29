FROM ubuntu:24.04
RUN apt-get update -qq && apt-get install -y -qq --no-install-recommends clang lld git ca-certificates curl tar gzip libc6-dev >/dev/null
ARG BLOOD_VERSION=0.0.26
ARG BLOOD_SHA256=48d8559540831112ae35d5699db990eec5176566eee8e3ac29505fd34e62c1e6
RUN curl -fsSL -o /tmp/b.tgz https://github.com/anomalyco/blood/releases/download/v${BLOOD_VERSION}/blood-${BLOOD_VERSION}-linux-x86_64.tar.gz \
 && echo "${BLOOD_SHA256}  /tmp/b.tgz" | sha256sum -c - && mkdir -p /opt/blood && tar -xzf /tmp/b.tgz -C /opt/blood && rm /tmp/b.tgz
ENV PATH=/opt/blood:$PATH BLOOD_TOOLCHAIN=local BLOOD_TOOLCHAIN_AUTO=0
