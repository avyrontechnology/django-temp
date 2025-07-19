FROM python:3.11.8-alpine

ENV PYTHONUNBUFFERED 1
ENV PYTHONPATH=/fmgeadda

EXPOSE 8000
WORKDIR /fmgeadda

COPY poetry.lock pyproject.toml ./

RUN pip3 install poetry==1.8.3 && \
    poetry config virtualenvs.create false && \
    poetry install && \
    mkdir -p /var/log/FMGEADDA_SERVICE/

# Create a directory for logs
RUN mkdir -p /var/log/FMGEADDA_SERVICE/

COPY . /fmgeadda

# Ensure the entrypoint script is executable
RUN chmod +x ./docker-entrypoint.sh

# Set the entrypoint
ENTRYPOINT ["sh", "./docker-entrypoint.sh"]

# Run the app using Gunicorn with multiple workers and threads
# CMD ["poetry", "run", "gunicorn", "fmgeadda.wsgi:application", "--bind", "0.0.0.0:8000", "--workers=3", "--threads=3"]