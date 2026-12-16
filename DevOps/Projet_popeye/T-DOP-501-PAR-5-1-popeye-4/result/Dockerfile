FROM node:24-slim 
WORKDIR /app
COPY package*.json ./
RUN npm ci
COPY . .
EXPOSE 80
USER node
CMD ["node", "server.js"]