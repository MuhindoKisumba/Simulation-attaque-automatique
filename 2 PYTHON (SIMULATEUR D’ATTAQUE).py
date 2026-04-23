import psycopg2
import random
import datetime

conn = psycopg2.connect("dbname=gestion_ecole user=postgres password=mot_de_passe")
cur = conn.cursor()

users = ["admin","user1","guest"]
ips = ["192.168.1.10","185.23.44.1","102.34.55.2"]

def simulate_bruteforce():
    for _ in range(10):
        cur.execute("""
        INSERT INTO log_ssh(username, ip, status, created_at)
        VALUES (%s,%s,'failed',NOW())
        """, (random.choice(users), random.choice(ips)))

def simulate_db_attack():
    cur.execute("""
    INSERT INTO log_db(username, ip, query, created_at)
    VALUES (%s,%s,'SELECT * FROM sensitive_table',NOW())
    """, (random.choice(users), random.choice(ips)))

def simulate_firewall():
    cur.execute("""
    INSERT INTO log_firewall(ip, action, port, created_at)
    VALUES (%s,'blocked',22,NOW())
    """, (random.choice(ips),))

# Lancer simulation
simulate_bruteforce()
simulate_db_attack()
simulate_firewall()

conn.commit()
print(" Simulation envoyée")
