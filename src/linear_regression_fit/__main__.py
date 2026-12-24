import argparse, json
from . import solve
p=argparse.ArgumentParser(description='Fit simple least-squares slope and intercept with explicit degenerate-x rejection.')
p.add_argument("payload",help="JSON object of function inputs")
a=p.parse_args()
print(json.dumps(solve(**json.loads(a.payload)),indent=2))
