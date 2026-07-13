import mysql.connector
from config import DB_HOST, DB_USER, DB_PASSWORD, DB_NAME

# ==========================
# Database Connection
# ==========================

connection = mysql.connector.connect(
    host=DB_HOST,
    user=DB_USER,
    password=DB_PASSWORD,
    database=DB_NAME
)

cursor = connection.cursor()


# ==========================
# Save Packet
# ==========================

def save_packet(source_ip, destination_ip, protocol, status):
    try:
        sql = """
        INSERT INTO packets
        (source_ip, destination_ip, protocol, status)
        VALUES (%s, %s, %s, %s)
        """

        values = (
            source_ip,
            destination_ip,
            protocol,
            status
        )

        cursor.execute(sql, values)
        connection.commit()

    except Exception as e:
        print("Database Error:", e)


# ==========================
# Get Recent Alerts
# ==========================

def get_recent_alerts():
    try:
        sql = """
        SELECT
            source_ip,
            destination_ip,
            protocol,
            capture_time
        FROM packets
        WHERE status = 'Alert'
        ORDER BY id DESC
        LIMIT 10
        """

        cursor.execute(sql)

        return cursor.fetchall()

    except Exception as e:
        print("Database Error:", e)
        return []


# ==========================
# Total Packets
# ==========================

def get_total_packets():
    try:
        cursor.execute("SELECT COUNT(*) FROM packets")
        return cursor.fetchone()[0]

    except Exception as e:
        print("Database Error:", e)
        return 0


# ==========================
# Close Connection
# ==========================

def close_connection():
    if connection.is_connected():
        cursor.close()
        connection.close()


def get_all_alerts():
    try:
        sql = """
        SELECT source_ip,
               destination_ip,
               protocol,
               capture_time
        FROM packets
        WHERE status='Alert'
        ORDER BY id DESC
        """

        cursor.execute(sql)
        return cursor.fetchall()

    except Exception as e:
        print("Database Error:", e)
        return []