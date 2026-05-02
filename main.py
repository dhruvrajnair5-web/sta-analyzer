from sample_circuit import create_sample_circuit
from timing_engine import (
    build_graph,
    compute_arrival_times,
    compute_required_times,
    compute_slack,
    check_violations,
    find_critical_path,
    check_setup_violations,
    check_hold_violations,
    visualize_graph
)

# Create circuit
nodes, edges = create_sample_circuit()

# Build graph
G = build_graph(nodes, edges)

# Compute arrival times
arrival = compute_arrival_times(G)

# Set clock period
clock_period = 3
clock_skew = -1   # try 0, 1, -1 later

# Compute required times
required = compute_required_times(G, clock_period)

# Compute slack
slack = compute_slack(arrival, required)

# Check violations
violations = check_violations(slack)

print("\nArrival Times:")
for node, time in arrival.items():
    print(f"{node}: {time}")

print("\nRequired Times:")
for node, time in required.items():
    print(f"{node}: {time}")

print("\nSlack:")
for node, s in slack.items():
    print(f"{node}: {s}")

print("\nViolations:")
print(violations if violations else "None")
critical_path = find_critical_path(G, arrival, slack)

print("\nCritical Path:")
print(" → ".join(critical_path))

setup_v = check_setup_violations(G, arrival, clock_period, clock_skew)
hold_v = check_hold_violations(G, arrival, clock_skew)

print("\nSetup Violations:")
print(setup_v if setup_v else "None")

print("\nHold Violations:")
print(hold_v if hold_v else "None")

# Visualize the graph
visualize_graph(G, critical_path, arrival, required, slack)