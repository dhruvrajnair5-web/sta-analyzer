import networkx as nx
import matplotlib.pyplot as plt

def build_graph(nodes, edges):
    G = nx.DiGraph()

    # Add nodes
    for node in nodes:
        G.add_node(node.name, obj=node)

    # Add edges
    for edge in edges:
        G.add_edge(edge.src.name, edge.dest.name, delay=edge.delay)

    return G


def compute_arrival_times(G):
    arrival = {}

    # Topological order
    topo = list(nx.topological_sort(G))

    for node in topo:
        preds = list(G.predecessors(node))

        if not preds:
            arrival[node] = 0
        else:
            arrival[node] = max(
                arrival[p] + G[p][node]['delay']
                for p in preds
            )

    return arrival

def compute_required_times(G, clock_period):
    required = {}

    # Reverse topological order
    topo = list(nx.topological_sort(G))[::-1]

    for node in topo:
        succs = list(G.successors(node))

        if not succs:
            # Output node (FF)
            required[node] = clock_period
        else:
            required[node] = min(
                required[s] - G[node][s]['delay']
                for s in succs
            )

    return required

def compute_slack(arrival, required):
    slack = {}
    for node in arrival:
        slack[node] = required[node] - arrival[node]
    return slack

def check_violations(slack):
    violations = []
    for node, s in slack.items():
        if s < 0:
            violations.append(node)
    return violations

def find_critical_path(G, arrival, slack):
    # Find nodes with no outgoing edges (end nodes)
    end_nodes = [n for n in G.nodes if G.out_degree(n) == 0]

    # Pick the one with worst slack
    end_node = min(end_nodes, key=lambda n: slack[n])

    path = [end_node]
    current = end_node

    while True:
        preds = list(G.predecessors(current))

        if not preds:
            break

        # Pick predecessor with max arrival contribution
        best_pred = max(
            preds,
            key=lambda p: arrival[p] + G[p][current]['delay']
        )

        path.append(best_pred)
        current = best_pred

    path.reverse()
    return path

def check_setup_violations(G, arrival, clock_period, clock_skew):
    violations = []

    for node in G.nodes:
        node_obj = G.nodes[node]['obj']

        if node_obj.type == "ff":
            # Check incoming paths
            preds = list(G.predecessors(node))

            for p in preds:
                data_arrival = arrival[p] + G[p][node]['delay']

                if data_arrival > (clock_period - node_obj.setup + clock_skew):
                    violations.append((p, node))

    return violations

def check_hold_violations(G, arrival, clock_skew):
    violations = []

    for node in G.nodes:
        node_obj = G.nodes[node]['obj']

        if node_obj.type == "ff":
            preds = list(G.predecessors(node))

            for p in preds:
                data_arrival = arrival[p] + G[p][node]['delay']

                if (data_arrival + clock_skew) < node_obj.hold:
                    violations.append((p, node))

    return violations

def visualize_graph(G, critical_path, arrival, required, slack):
    pos = nx.spring_layout(G, seed=42)

    labels = {
        node: f"{node}\nA={arrival[node]}\nR={required[node]}\nS={slack[node]}"
        for node in G.nodes
    }

    node_colors = [
        "red" if slack[node] < 0 else
        "orange" if G.nodes[node]['obj'].type == "ff" else
        "lightblue"
        for node in G.nodes
    ]

    critical_edges = list(zip(critical_path, critical_path[1:]))

    edge_colors = [
        "red" if (u, v) in critical_edges else "black"
        for u, v in G.edges()
    ]

    edge_labels = {
        (u, v): G[u][v]['delay']
        for u, v in G.edges()
    }

    nx.draw(
        G,
        pos,
        labels=labels,
        node_color=node_colors,
        edge_color=edge_colors,
        node_size=2000,
        font_size=8
    )

    nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels)

    plt.title("Static Timing Analysis Graph")
 