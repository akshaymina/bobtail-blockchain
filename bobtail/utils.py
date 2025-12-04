
import sys, time, datetime

def log(msg: str):
    ts = datetime.datetime.now().strftime('%H:%M:%S')
    print(f"[{ts}] {msg}")
    sys.stdout.flush()

def progress(i, n, prefix=''):
    if n <= 0: return
    if i % max(1, n//20) == 0 or i == n-1:
        pct = int(100*(i+1)/n)
        log(f"{prefix} {pct}% ({i+1}/{n})")
