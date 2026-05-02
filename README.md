# Static Timing Analysis (STA) Tool

A full-stack Static Timing Analysis (STA) tool for digital circuits that computes timing metrics, detects violations, and visualizes critical paths.



## Features

- Compute **Arrival Time**, **Required Time**, and **Slack**
- Detect **Setup Violations** and **Hold Violations**
- Identify and highlight the **Critical Path**
- Visualize circuit timing graph with annotated nodes
- Interactive web UI for changing clock and skew
- Backend API using FastAPI


## Tech Stack

- Python
- FastAPI
- NetworkX
- Matplotlib
- HTML + JavaScript



##  Project Structure

# How It Works

1. Circuit is modeled as a **directed graph**
2. Forward traversal computes **Arrival Time**
3. Backward traversal computes **Required Time**
4. Slack is calculated:
5. Violations:
   - Setup → data arrives too late
   - Hold → data arrives too early
6. Critical path = path with worst slack



## How to Run

## Install dependencies
pip install -r requirements.txt



## Run Backend
uvicorn sta_api:app --reload

Runs at:
http://127.0.0.1:8000


## Run Frontend
python -m http.server 5500

Open:
http://localhost:5500


## Example Output

- Critical Path: FF1 → AND1 → OR1 → FF2
- Slack values for each node
- Setup violations detected
- Graph visualization with highlighted critical path



## Visualization

- Nodes show:
  - A = Arrival Time
  - R = Required Time
  - S = Slack
- Red nodes → violations
- Red edges → critical path


## Use Cases

- Learning Static Timing Analysis
- Digital design / VLSI concepts
- Graph-based algorithm visualization
- Full-stack engineering demo

## Future Improvements

- Custom circuit input from UI
- Multi-cycle path support
- False path handling
- Better UI (React / visualization libraries)


## Author

Dhruv Raj Nair
