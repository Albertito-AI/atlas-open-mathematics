"""Replay the working note via the maintained certificate checker."""
import json
from rank_cert import verify

if __name__ == "__main__":
    print(json.dumps(verify(), indent=2))
