import pprint
import argparse
import json
from pathlib import Path 
from collections.abc import Iterator
import sys

def iter_run_logs(
        log_path: str,
        target_run_id: str,
        id_field: str = "run_id"
    ) -> Iterator[dict]:
    with open(log_path, mode="r", encoding="utf-8") as file:
        for line_num, raw_line in enumerate(file, start=1):
            line = raw_line.strip()
            if not line:
                continue
            try:
                record = json.loads(line)
            except json.JSONDecodeError:
                continue
            if isinstance(record, dict) and record.get(id_field) == target_run_id:
                yield record
def pretty_print_event(event: str) -> str:
    return pprint.pprint(event, sort_dicts=False)
    

def retrieve_logs(log_path: Path, run_id: str) -> None:
    events = iter_run_logs(log_path, run_id)
    found = False
    for event in events:
        found = True
        pretty_print_event(event)
    if not found:
        print(f"No events found for run_id: {run_id}")

def main():
    
    parser = argparse.ArgumentParser(description="Retrieve and pretty print agent logs for a given run")
    parser.add_argument("runid", type=str, help="the run id for the requested trajectory")
    parser.add_argument("--logfile")
    parser.add_argument("--output", type=Path, help="optional output filepath")

    args = parser.parse_args()
    if args.logfile:
        log_path = Path(args.logfile)
    else:
        log_path = Path("agent_log.jsonl")

    events = iter_run_logs(log_path, args.runid)

    found = False

    
    for event in events:
        found = True
        pretty_print_event(event)
    if not found:
        print(f"No events found for run_id: {args.runid}")
    

if __name__ == "__main__":
    sys.exit(main())    

    # retrieve_logs(log_path, args.runid)





    


