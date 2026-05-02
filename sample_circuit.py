from graph_model import Node, Edge

def create_sample_circuit():
    # Create nodes
    ff1 = Node("FF1", "ff", setup=1, hold=1)
    and1 = Node("AND1", "gate", delay=2)
    or1 = Node("OR1", "gate", delay=3)
    ff2 = Node("FF2", "ff", setup=1, hold=1)

    nodes = [ff1, and1, or1, ff2]

    # Create edges with delays
    edges = [
        Edge(ff1, and1, 1),
        Edge(and1, or1, 2),
        Edge(or1, ff2, 1)
    ]

    return nodes, edges