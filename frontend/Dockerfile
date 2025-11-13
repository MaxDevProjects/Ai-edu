FROM node:20-alpine AS base
WORKDIR /app
COPY package.json ./
RUN npm install --production=false
COPY . .
RUN npm run build

FROM node:20-alpine
WORKDIR /app
COPY --from=base /app/.output ./.output
COPY --from=base /app/package.json ./package.json
RUN npm install --omit=dev
CMD ["node", ".output/server/index.mjs"]
