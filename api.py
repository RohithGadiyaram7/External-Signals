from fastapi import FastAPI
from data_generator import generate_complaints
from parser import parse_complaint
from spike_detector import detect_spikes
from normalizer import normalize
from db import connect_db, insert_event

app = FastAPI()

@app.get("/")
def home():
    return {"message": "External Signal API Running"}

@app.get("/run-pipeline")
def run_pipeline():
    raw_data = generate_complaints(50)
    parsed = [parse_complaint(r) for r in raw_data]
    spiked = detect_spikes(parsed)
    normalized = [normalize(r) for r in spiked]

    conn = connect_db()

    for event in normalized:
        insert_event(conn, event)

    conn.close()

    return {"message": "Inserted into DB", "data": normalized[:5]}