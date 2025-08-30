FROM python:3.13.7-bookworm

WORKDIR /app

RUN apt-get update && apt-get install -y \
    gcc postgresql-client libpq-dev \
    && apt-get clean


COPY requirements.txt .

RUN pip install -r requirements.txt
RUN pip install gunicorn

COPY . .

COPY entrypoint.sh .
RUN chmod +x entrypoint.sh

EXPOSE 8000

CMD ["/bin/bash","entrypoint.sh"]