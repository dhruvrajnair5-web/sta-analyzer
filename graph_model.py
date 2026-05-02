class Node:
    def __init__(self, name, node_type="gate", delay=0, setup=0, hold=0):
        self.name = name
        self.type = node_type   # 'ff' or 'gate'
        self.delay = delay
        self.setup = setup
        self.hold = hold


class Edge:
    def __init__(self, src, dest, delay):
        self.src = src
        self.dest = dest
        self.delay = delay