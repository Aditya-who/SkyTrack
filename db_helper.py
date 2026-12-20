
import mysql.connector
import streamlit as st


class DB:
    def __init__(self):

        config = st.secrets["connections"]["mysql"]

        self.conn = mysql.connector.connect(
            host=config["host"],
            user=config["username"],
            password=config["password"],
            port=int(config["port"]),
            database=config["database"],

            ssl_ca=config["ssl_ca"],
            ssl_verify_cert=True,
            ssl_verify_identity=True,
            use_pure=True
        )

        self.mycursor = self.conn.cursor()

        print("Connection Established")
        print("Cursor Created:", self.mycursor is not None)

    def fetch_city_names(self):
        self.mycursor.execute("""
            SELECT t1.source_city
            FROM (
                SELECT source_city FROM flights_data
                UNION
                SELECT destination_city FROM flights_data
            ) t1
            GROUP BY t1.source_city;
        """)

        data = self.mycursor.fetchall()
        city = []

        for item in data:
            city.append(item[0])

        return city

    def fetch_all_flights(self, source, destination):
        self.mycursor.execute("""
            SELECT airline, flight, source_city, departure_time,
                   arrival_time, destination_city, duration, price
            FROM flights_data
            WHERE source_city = %s AND destination_city = %s;
        """, (source, destination))

        data = self.mycursor.fetchall()
        return data

    def fetch_airline_freq(self):
        airline = []
        frequency = []

        self.mycursor.execute("""
            SELECT airline, COUNT(*)
            FROM flights_data
            GROUP BY airline;
        """)

        data = self.mycursor.fetchall()

        for i in data:
            airline.append(i[0])
            frequency.append(i[1])

        return airline, frequency

    def busy_airport(self):
        city = []
        frequency = []

        self.mycursor.execute("""
            SELECT t.source_city, COUNT(*)
            FROM (
                SELECT source_city FROM flights_data
                UNION ALL
                SELECT destination_city FROM flights_data
            ) t
            GROUP BY t.source_city
            ORDER BY COUNT(*) DESC;
        """)

        data = self.mycursor.fetchall()

        for item in data:
            city.append(item[0])
            frequency.append(item[1])

        return city, frequency

    def flight_time_price(self):
        time = []
        avg_price = []

        self.mycursor.execute("""
            SELECT departure_time, AVG(price) AS avg_price
            FROM flights_data
            GROUP BY departure_time
            ORDER BY avg_price;
        """)

        data = self.mycursor.fetchall()

        for item in data:
            time.append(item[0])
            avg_price.append(item[1])

        return time, avg_price
