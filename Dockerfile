FROM python:3.11.8-slim

ENV PYTHONUNBUFFERED 1

EXPOSE 8000
WORKDIR /fmgeadda

COPY poetry.lock pyproject.toml ./

RUN pip3 install poetry==1.8.3
RUN poetry config virtualenvs.create false
RUN poetry install
RUN mkdir -p /var/log/FMGEADDA_SERVICE/

COPY . ./

# Run the Django development server (for development purposes)
CMD ["poetry", "run", "python", "fmgeadda/manage.py", "runserver", "0.0.0.0:8000"]

