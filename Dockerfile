FROM python:2.7
COPY . /tmp
RUN pip install flask psycopg2
EXPOSE 8080
CMD ["python", "/tmp/proj_app.py"]
