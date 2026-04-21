import json
from data_generator import generate_complaints
from parser import parse_complaint
from spike_detector import detect_spikes
from normalizer import normalize

def run_pipeline():
    
    raw_data = generate_complaints(100)

    parsed = [parse_complaint(r) for r in raw_data]

    spiked = detect_spikes(parsed)

    normalized = [normalize(r) for r in spiked]

    with open("output.json", "w") as f:
        json.dump(normalized, f, indent=2)

    print("✅ Pipeline completed. Check output.json")

if __name__ == "__main__":
    run_pipeline() 
    