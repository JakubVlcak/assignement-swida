FROM node:lts-alpine AS build-stage
WORKDIR /app
COPY package*.json ./
RUN npm install
COPY ./ .
ENV NODE_ENV=production
RUN npm run build

FROM nginx:alpine AS production-stage
RUN mkdir /app
COPY --from=build-stage /app/dist /app
COPY app.conf /etc/nginx/conf.d/default.conf
RUN chmod -R 755 /app