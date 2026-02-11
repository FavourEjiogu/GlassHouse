# chore(docker): add nodejs dockerfile for csrf lab
FROM node:18-slim
WORKDIR /app
COPY package.json .
RUN npm install
COPY app.js .
EXPOSE 5007
CMD ["node", "app.js"]
