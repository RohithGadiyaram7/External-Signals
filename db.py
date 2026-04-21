import psycopg2

def connect_db():
    conn = psycopg2.connect(
        dbname="telecom_db",
        user="postgres",
        password="1234",
        host="localhost",
        port="5432"
    )
    return conn


def insert_event(conn, event):
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO events (
        event_type, timestamp, geo, entity_id,
        domain, name, value, severity, spike
    )
    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
    """, (
        event["event_type"],
        event["timestamp"].replace("T", " ").split("+")[0],
        event["geo"],
        event["entity_id"],
        event["domain"],
        event["name"],
        event["value"],
        event["severity"],
        event["tags"]["spike"]
    ))

    conn.commit()
    cursor.close()