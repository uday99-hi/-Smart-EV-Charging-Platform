import psycopg2

def get_connection():
    return psycopg2.connect(
        host="localhost",
        database="smart_ev_charging",
        user="postgres",
        password="REMOVED_SECRET",
        port="5432"
    )