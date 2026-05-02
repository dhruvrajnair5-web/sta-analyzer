import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import io
import base64
from timing_engine import visualize_graph
from fastapi import FastAPI
from fastapi import Query
from fastapi.middleware.cors import CORSMiddleware
from sample_circuit import create_sample_circuit
from timing_engine import (
    build_graph,
    compute_arrival_times,
    compute_required_times,
    compute_slack,
    find_critical_path,
    check_setup_violations,
    check_hold_violations
)

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # for local dev
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "STA Analyzer Running"}

@app.get("/analyze")
def analyze(clock: int = Query(3), skew: int = Query(0)):
    nodes, edges = create_sample_circuit()
    G = build_graph(nodes, edges)

    arrival = compute_arrival_times(G)
    required = compute_required_times(G, clock)
    slack = compute_slack(arrival, required)

    critical_path = find_critical_path(G, arrival, slack)

    setup_v = check_setup_violations(G, arrival, clock, skew)
    hold_v = check_hold_violations(G, arrival, skew)

    # ✅ GENERATE GRAPH HERE
    
    plt.figure()
    visualize_graph(G, critical_path, arrival, required, slack)

    buf = io.BytesIO()
    plt.savefig(buf, format="png")
    buf.seek(0)

    image_base64 = base64.b64encode(buf.read()).decode("utf-8")
    plt.close()

    return {
        "clock": clock,
        "skew": skew,
        "arrival": arrival,
        "required": required,
        "slack": slack,
        "critical_path": critical_path,
        "setup_violations": setup_v,
        "hold_violations": hold_v,
        "graph": image_base64
    }

# Generate plot
