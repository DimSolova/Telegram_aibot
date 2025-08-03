FROM python

WORKDIR /app

COPY requirements.txt

RUN pip instal --no-cache-dir -r requirements.txt

COPY . .

CMD ['python', 'run.py']