FROM python:3.14-slim 
ENV PYTHONUNBUFFERED=1
RUN adduser --system --group --no-create-home poll
WORKDIR /app
COPY requirements.txt ./
RUN pip install -r requirements.txt --no-cache-dir
COPY . .
EXPOSE 80
USER poll
CMD ["gunicorn", "--bind", "0.0.0.0:80", "wsgi:app", "--no-control-socket"]