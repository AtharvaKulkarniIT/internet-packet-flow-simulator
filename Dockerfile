FROM node:22-alpine AS frontend-build
WORKDIR /app/frontend
COPY frontend/package*.json ./
RUN npm ci
COPY frontend/ ./
RUN npm run build

FROM gcc:12-bookworm AS solver-build
WORKDIR /src
COPY backend/ ./backend/
RUN mkdir -p /out && g++ -std=c++17 -O2 \
    backend/main.cpp \
    backend/dinic.cpp \
    backend/edmonds_karp.cpp \
    backend/goldberg_tarjan.cpp \
    backend/mcmf.cpp \
    backend/boykov_kolmogorov.cpp \
    -o /out/flow_solver

FROM python:3.12-slim-bookworm
WORKDIR /app
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt
COPY server.py ./
RUN mkdir -p backend
COPY --from=solver-build /out/flow_solver ./backend/flow_solver
COPY --from=frontend-build /app/frontend/dist ./frontend/dist
ENV HOST=0.0.0.0
ENV PORT=10000
EXPOSE 10000
CMD ["sh", "-c", "waitress-serve --listen=${HOST:-0.0.0.0}:${PORT:-10000} server:app"]