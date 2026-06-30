FROM eclipse-temurin:21-jdk

WORKDIR /workspace

RUN apt-get update && \
    apt-get install -y curl && \
    curl -L https://www.antlr.org/download/antlr-4.13.2-complete.jar \
    -o /usr/local/lib/antlr.jar

CMD ["tail", "-f", "/dev/null"]