"""Offline evaluator for the repository's fictional rack-record policy."""
import argparse
import csv
import json
import random
from pathlib import Path
import sys

FIELDS = ["request_id", "role", "device", "assigned_rack", "requested_rack", "action", "policy_hour"]


def evaluate(request):
    reasons = []
    if request.get("role") != "operator":
        reasons.append("role must be operator")
    if request.get("device") != "managed":
        reasons.append("device status must be managed; unknown is not sufficient")
    if not request.get("assigned_rack") or request.get("assigned_rack") != request.get("requested_rack"):
        reasons.append("requested rack must match a nonempty assigned rack")
    if request.get("action") != "read":
        reasons.append("action must be read")
    try:
        hour = int(str(request.get("policy_hour", "")))
        valid_hour = 0 <= hour <= 23
    except ValueError:
        hour, valid_hour = -1, False
    if not valid_hour:
        reasons.append("policy hour must be a whole hour from 0 through 23")
    elif not 9 <= hour < 17:
        reasons.append("time must be at least 09:00 and before 17:00")
    return not reasons, reasons


def load_requests(path):
    with path.open(encoding="utf-8", newline="") as stream:
        reader = csv.DictReader(stream)
        if reader.fieldnames != FIELDS:
            raise ValueError("CSV header must be: " + ",".join(FIELDS))
        rows, ids = [], set()
        for row in reader:
            if None in row or any(value is None or not value.strip() for value in row.values()):
                raise ValueError("Each CSV row must contain seven nonempty values; use unknown for unknown attributes")
            row = {key: value.strip() for key, value in row.items()}
            if row["request_id"] in ids:
                raise ValueError("Duplicate request ID: " + row["request_id"])
            ids.add(row["request_id"])
            rows.append(row)
        if not rows:
            raise ValueError("CSV has no requests")
        return rows


def select_requests(rows, selection=None):
    if selection is None:
        return rows
    ids = [item.strip() for item in selection.split(",")]
    if any(not item for item in ids) or len(ids) != len(set(ids)):
        raise ValueError("Request IDs must be nonempty and unique")
    by_id = {row["request_id"]: row for row in rows}
    unknown = [item for item in ids if item not in by_id]
    if unknown:
        raise ValueError("Unknown request IDs: " + ", ".join(unknown))
    return [by_id[item] for item in ids]


def order_requests(rows, shuffle=False, seed=None):
    ordered = list(rows)
    if shuffle:
        random.Random(seed).shuffle(ordered)
    return ordered


def run(rows, quiz=False, ask=input, emit=print, label="First-attempt"):
    missed = []
    for row in rows:
        allowed, reasons = evaluate(row)
        answer = "allow" if allowed else "deny"
        if quiz:
            emit("Request " + row["request_id"] + ": " + ", ".join(key + "=" + row[key] for key in FIELDS[1:]))
            prediction = ask("Your decision (allow/deny): ").strip().lower()
            while prediction not in ("allow", "deny"):
                prediction = ask("Enter allow or deny: ").strip().lower()
            if prediction != answer:
                missed.append(row["request_id"])
        emit(row["request_id"] + ": " + answer.upper() + " — " + ("; ".join(reasons) if reasons else "all five policy conditions pass"))
    if quiz:
        emit(label + " score: " + str(len(rows) - len(missed)) + "/" + str(len(rows)))
        emit("Review request IDs: " + (", ".join(missed) or "none"))
        emit("This score describes these fictional cases, not exam readiness.")
    return missed


def run_session(rows, quiz=False, retry=False, ask=input, emit=print):
    missed = run(rows, quiz=quiz, ask=ask, emit=emit)
    if retry:
        if missed:
            emit("Retry round: review the explanations, then predict the missed requests again.")
            retry_rows = [row for row in rows if row["request_id"] in missed]
            return missed, run(retry_rows, quiz=True, ask=ask, emit=emit, label="Retry")
        emit("No retry needed: no first-attempt misses.")
    return missed, []


def build_report(rows, missed, retry_missed, retry_requested):
    report = {
        "format_version": 1,
        "request_ids": [row["request_id"] for row in rows],
        "first_attempt": {
            "total": len(rows), "correct": len(rows) - len(missed),
            "missed_ids": list(missed),
        },
        "retry": None,
        "scope": "Fictional policy exercise; scores do not establish exam readiness.",
    }
    if retry_requested and missed:
        report["retry"] = {
            "total": len(missed), "correct": len(missed) - len(retry_missed),
            "missed_ids": list(retry_missed),
        }
    return report


def save_report(path, report):
    # Exclusive creation also protects against a file appearing during the quiz.
    with path.open("x", encoding="utf-8") as stream:
        json.dump(report, stream, indent=2)
        stream.write("\n")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, default=Path(__file__).resolve().parents[2] / "labs/55-access-policy/requests.csv")
    parser.add_argument("--quiz", action="store_true", help="predict each decision before seeing feedback")
    parser.add_argument("--ids", help="comma-separated request IDs in the desired practice order")
    parser.add_argument("--retry-missed", action="store_true", help="retry first-attempt misses once; requires --quiz")
    parser.add_argument("--shuffle", action="store_true", help="shuffle the selected requests")
    parser.add_argument("--seed", type=int, help="repeat a shuffle order; requires --shuffle")
    parser.add_argument("--report", type=Path, help="save a completed quiz as JSON to a new file")
    args = parser.parse_args(argv)
    if args.report is not None and not args.quiz:
        parser.error("--report requires --quiz")
    if args.seed is not None and not args.shuffle:
        parser.error("--seed requires --shuffle")
    if args.retry_missed and not args.quiz:
        parser.error("--retry-missed requires --quiz")
    try:
        if args.report is not None and args.report.exists():
            raise ValueError("Report already exists; choose a new filename")
        rows = order_requests(select_requests(load_requests(args.data), args.ids), args.shuffle, args.seed)
        missed, retry_missed = run_session(rows, quiz=args.quiz, retry=args.retry_missed)
        if args.report is not None:
            save_report(args.report, build_report(rows, missed, retry_missed, args.retry_missed))
            print("Session report saved: " + str(args.report))
    except (OSError, ValueError) as error:
        print("Input error: " + str(error), file=sys.stderr)
        return 2
    except (EOFError, KeyboardInterrupt):
        print("\nSession stopped; no progress was saved.", file=sys.stderr)
        return 130
    return 0


if __name__ == "__main__":
    sys.exit(main())
