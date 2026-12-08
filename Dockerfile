FROM alpine:3.25
RUN apk add --no-cache curl
CMD ["echo", "Docker image running for 2544388oss"]
