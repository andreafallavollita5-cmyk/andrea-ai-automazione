#!/usr/bin/env python3
"""
DM Tracker - Automated tracking for Instagram outbound DMs
"""
import csv
import sys
from datetime import datetime, timedelta
from pathlib import Path
from typing import List, Dict, Optional
import argparse

CSV_PATH = Path(__file__).parent / "dm_tracking_weekly.csv"

SEARCH_STRINGS = [
    "titolare commercialista Milano",
    "CEO e-commerce Italia",
    "responsabile operations Milano",
    "founder SaaS Italia",
    "direttore marketing Milano",
    "titolare studio Milano",
    "e-commerce manager Italia"
]

def load_csv():
    if not CSV_PATH.exists():
        return []
    with open(CSV_PATH, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        rows = list(reader)
        for row in rows:
            if "Target Profile" in row:
                row["Target"] = row["Target Profile"]
            if "Search String Used" in row:
                row["Search String"] = row["Search String Used"]
        return rows

def save_csv(rows):
    fieldnames = ["Data", "Target Profile", "Search String Used", "DM Sent", "Replied", "Call Booked", "Notes"]
    with open(CSV_PATH, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for row in rows:
            out_row = {
                "Data": row.get("Data", ""),
                "Target Profile": row.get("Target", ""),
                "Search String Used": row.get("Search String", ""),
                "DM Sent": row.get("DM Sent", "0"),
                "Replied": row.get("Replied", "0"),
                "Call Booked": row.get("Call Booked", "0"),
                "Notes": row.get("Notes", "")
            }
            writer.writerow(out_row)

def get_today_row(rows):
    today = datetime.now().strftime("%Y-%m-%d")
    for row in rows:
        if row.get("Data", "") == today:
            return row
    day_idx = len([r for r in rows if r.get("Data", "") < today and r.get("Data", "") != "Totale Settimanale"]) % 7
    new_row = {
        "Data": today,
        "Target": "",
        "Search String": SEARCH_STRINGS[day_idx],
        "DM Sent": "0",
        "Replied": "0",
        "Call Booked": "0",
        "Notes": ""
    }
    rows.append(new_row)
    return new_row

def cmd_status(args):
    rows = load_csv()
    today = datetime.now().strftime("%Y-%m-%d")
    week_start = (datetime.now() - timedelta(days=datetime.now().weekday())).strftime("%Y-%m-%d")
    week_rows = [r for r in rows if r.get("Data", "") >= week_start and r.get("Data", "") != "Totale Settimanale"]
    print("\n" + "="*60)
    print("DM TRACKER - Settimana dal " + week_start)
    print("="*60)
    print("{:<12} {:<30} {:>5} {:>7} {:>6} {}".format("Data", "Search String", "Sent", "Replied", "Calls", "Notes"))
    print("-"*60)
    total_sent = total_replied = total_calls = 0
    for row in week_rows:
        sent = int(row.get("DM Sent", 0) or 0)
        replied = int(row.get("Replied", 0) or 0)
        calls = int(row.get("Call Booked", 0) or 0)
        total_sent += sent
        total_replied += replied
        total_calls += calls
        marker = " [OGGI]" if row.get("Data", "") == today else ""
        print("{:<12} {:<30} {:>5} {:>7} {:>6} {}{}".format(row.get("Data", ""), row.get("Search String", ""), sent, replied, calls, row.get("Notes", ""), marker))
    print("-"*60)
    print("{:<12} {:<30} {:>5} {:>7} {:>6}".format("TOTALE", "", total_sent, total_replied, total_calls))
    if total_sent > 0:
        print("{:<12} Reply rate: {:.1f}% | Call rate: {:.1f}%".format("", total_replied/total_sent*100, total_calls/total_sent*100))
    today_row = get_today_row(rows)
    print("   Target da contattare: {}".format(today_row.get("Target", "") or "(da compilare)"))
    print("   DM inviati: {} / 15".format(today_row.get("DM Sent", "0")))
def cmd_log(args):
    rows = load_csv()
    row = get_today_row(rows)
    if args.sent is not None:
        row["DM Sent"] = str(args.sent)
    if args.replied is not None:
        row["Replied"] = str(args.replied)
    if args.calls is not None:
        row["Call Booked"] = str(args.calls)
    if args.target:
        row["Target"] = args.target
    if args.notes:
        row["Notes"] = args.notes
    save_csv(rows)
    print("[OK] Aggiornato {}: Sent={}, Replied={}, Calls={}".format(row.get("Data", ""), row.get("DM Sent", "0"), row.get("Replied", "0"), row.get("Call Booked", "0")))
def cmd_next(args):
    rows = load_csv()
    today = datetime.now().strftime("%Y-%m-%d")
    day_idx = len([r for r in rows if r.get("Data", "") <= today and r.get("Data", "") != "Totale Settimanale"]) % 7
    print("Prossima search string (giorno {}/7):".format(day_idx+1))
    print("  \"{}\"".format(SEARCH_STRINGS[day_idx]))
def cmd_export_notion(args):
    rows = load_csv()
    out_path = CSV_PATH.parent / "dm_tracking_notion_export.csv"
    fieldnames = ["Date", "Name", "Role", "Company", "Search String", "DM Sent", "Replied", "Call Booked", "Status", "Notes"]
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for row in rows:
            if int(row.get("DM Sent", 0) or 0) > 0:
                writer.writerow({
                    "Date": row.get("Data", ""),
                    "Name": row.get("Target", "").split(" ")[0] if row.get("Target", "") else "",
                    "Role": "",
                    "Company": row.get("Target", "") if row.get("Target", "") else "",
                    "Search String": row.get("Search String", ""),
                    "DM Sent": row.get("DM Sent", "0"),
                    "Replied": row.get("Replied", "0"),
                    "Call Booked": row.get("Call Booked", "0"),
                    "Status": "Reply Received" if int(row.get("Replied", 0) or 0) > 0 else "Contacted",
                    "Notes": row.get("Notes", "")
                })
    print("[OK] Esportato per Notion: {}".format(out_path))

def main():
    parser = argparse.ArgumentParser(description="DM Tracker per Instagram Outbound")
    sub = parser.add_subparsers(dest="cmd", required=True)
    sub.add_parser("status", help="Mostra stato settimana corrente")
    sub.add_parser("next", help="Mostra prossima search string")
    sub.add_parser("export-notion", help="Esporta CSV per import Notion")
    p_log = sub.add_parser("log", help="Logga attivita di oggi")
    p_log.add_argument("--sent", type=int, help="DM inviati")
    p_log.add_argument("--replied", type=int, help="Risposte ricevute")
    p_log.add_argument("--calls", type=int, help="Call prenotate")
    p_log.add_argument("--target", help="Target contattato")
    p_log.add_argument("--notes", help="Note aggiuntive")
    args = parser.parse_args()
    if args.cmd == "status":
        cmd_status(args)
    elif args.cmd == "log":
        cmd_log(args)
    elif args.cmd == "next":
        cmd_next(args)
    elif args.cmd == "export-notion":
        cmd_export_notion(args)

if __name__ == "__main__":
    main()
