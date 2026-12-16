# ---------- Étape 1 : construire le .jar ----------
FROM maven:3.9-eclipse-temurin-25 AS build
WORKDIR /app
COPY pom.xml ./
RUN mvn -B dependency:resolve
COPY src ./src
RUN mvn -B package

# ---------- Étape 2 : image finale ----------
FROM eclipse-temurin:25-jre-alpine
RUN addgroup -S worker && adduser -S -D -H -G worker worker 
WORKDIR /app
COPY --from=build /app/target/worker-jar-with-dependencies.jar ./worker.jar
EXPOSE 80
USER worker
CMD ["java", "-jar", "worker.jar"]