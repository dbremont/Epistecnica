FROM python:3.12-slim
WORKDIR /srv
COPY bin/ bin/
COPY src/app/ src/app/
COPY src/corpus/ src/corpus/
COPY src/glossarium/ src/glossarium/
COPY src/qa/ src/qa/
COPY img/ img/
ENV PYTHONUNBUFFERED=1
# Indexes are built after the container starts (--index-on-start spawns
# bin/index_jobs.py as a detached process), so the image build stays fast
# and the server answers /api/health immediately. Progress is reported at
# GET /api/index/status.
EXPOSE 8000
CMD ["sh", "-c", "python bin/serve.py --port \"${PORT:-8000}\" --index-on-start"]
