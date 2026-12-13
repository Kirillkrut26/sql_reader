import csv

import psycopg2

conn = psycopg2.connect(host="localhost", user="postgres", password="", dbname="north")

with conn:
    with conn.cursor() as cur:
        with open('data/customers_data.csv', encoding='utf-8') as file:
            reader = csv.reader(file)
            next(reader)
            for i in reader:
                cur.execute('INSERT INTO customers VALUES (%s, %s, %s)', i)

        with open ('data/employees_data.csv', encoding='utf-8') as file:
            reader = csv.reader(file)
            next(reader)
            for i in reader:
                cur.execute('INSERT INTO employees VALUES (%s, %s, %s, %s, %s, %s)', i)

        with open('data/orders_data.csv', encoding='utf-8') as file:
            reader = csv.reader(file)
            next(reader)
            for i in reader:
                cur.execute('INSERT INTO orders VALUES (%s, %s, %s, %s, %s)', i)

conn.close()