FROM python:3.12
RUN mkdir /app
WORKDIR /app
COPY booking_svc/requirements.txt /app/requirements.txt
RUN python3 -m pip install -r /app/requirements.txt
COPY . /app
EXPOSE 8000
CMD ["uvicorn", "booking_svc.main:app", "--host", "0.0.0.0", "--port", "8000"]