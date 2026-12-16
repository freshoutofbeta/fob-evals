"""Run live cases or replay frozen responses. A threshold applies to every run."""
import argparse
import os
import re
import sys
from pathlib import Path

from .capture import capture
from .report import evaluate, read_cases, render, save


def arguments():
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--model", help="Gemini API model ID")
    source.add_argument("--replay", type=Path, help="saved run directory, offline")
    parser.add_argument("--prompt", type=Path, default=Path("prompts/v2.txt"))
    parser.add_argument("--cases", type=Path, default=Path("cases/cases.jsonl"))
    parser.add_argument("--runs", type=int, default=1)
    parser.add_argument("--concurrency", type=int, default=6)
    parser.add_argument("--interval", type=float, default=2.1, help="seconds between starts")
    parser.add_argument("--min-pass-rate", type=float, help="fraction from 0 to 1")
    args = parser.parse_args()
    if args.min_pass_rate is not None and not 0 <= args.min_pass_rate <= 1:
        parser.error("--min-pass-rate must be between 0 and 1")
    if min(args.runs, args.concurrency) < 1 or not 0 <= args.interval < float("inf"):
        parser.error("runs and concurrency must be positive, interval nonnegative")
    if args.model and not re.fullmatch(r"[a-zA-Z0-9._-]+", args.model):
        parser.error("use a plain model ID")
    if args.model and not os.environ.get("GEMINI_API_KEY"):
        parser.error("set GEMINI_API_KEY for live calls or use --replay")
    if args.replay and args.runs != 1:
        parser.error("replay reads a single saved run")
    return args


def main():
    args = arguments()
    cases = None if args.replay else read_cases(args.cases)
    failed = False
    for _ in range(args.runs):
        folder = args.replay or capture(args.model, args.prompt, cases,
                                        args.concurrency, args.interval)
        summary, verdicts = evaluate(folder)
        if not args.replay:
            save(folder, summary, verdicts)
        print(render(summary, verdicts))
        if summary["api_errors"]:
            print("Incomplete API coverage. Counted missing answers as failures.")
            failed |= summary["api_errors"] == summary["total"]
        if args.min_pass_rate is not None:
            rate = summary["pass_rate"]
            ok = rate >= args.min_pass_rate and summary["api_errors"] < summary["total"]
            print(f"Gate {'PASS' if ok else 'FAIL'}   {rate:.1%}   minimum {args.min_pass_rate:.1%}")
            failed |= not ok
    return int(failed)


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, KeyError) as error:
        sys.exit(f"Cannot evaluate run — {error}")
