FROM alpine:3.20
RUN apk add --no-cache curl
CMD ["echo", "Docker image running for 2544388oss"]
