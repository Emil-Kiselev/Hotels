FROM python:3.12
RUN mkdir /app
WORKDIR /app
COPY user_svc/requirements.txt /app/requirements.txt
RUN python3 -m pip install -r /app/requirements.txt
COPY . /app
EXPOSE 8002
CMD ["uvicorn", "user_svc.main:app", "--host", "0.0.0.0", "--port", "8002"]