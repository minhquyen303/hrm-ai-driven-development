FROM eclipse-temurin:21-jdk-jammy AS build
# The wrapper checksum is pinned to ZIP; without unzip it falls back to tar.gz.
RUN apt-get update && apt-get install -y --no-install-recommends unzip && rm -rf /var/lib/apt/lists/*
WORKDIR /workspace
COPY .mvn/ .mvn/
COPY mvnw pom.xml ./
RUN chmod +x mvnw
COPY src/ src/
ARG JWT_SECRET
RUN JWT_SECRET=${JWT_SECRET} ./mvnw -B -ntp verify

FROM eclipse-temurin:21-jre-jammy
WORKDIR /app
RUN groupadd --system hrm && useradd --system --gid hrm hrm
COPY --from=build --chown=hrm:hrm /workspace/target/hrm-backend-0.0.1-SNAPSHOT.jar app.jar
USER hrm
EXPOSE 8080
ENTRYPOINT ["java", "-jar", "/app/app.jar"]
