#!/usr/bin/env python3
# makima - by v

import os, random, subprocess, sys
from datetime import datetime, timedelta

class C:
	RESET, BOLD, DIM = "\033[0m", "\033[1m", "\033[2m"
	GREEN, CYAN = "\033[32m", "\033[36m"
	YELLOW, RED = "\033[33m", "\033[31m"

def banner():
	print(f"""
{C.RED}{C.BOLD}
  ███╗   ███╗ █████╗ ██╗  ██╗██╗███╗   ███╗ █████╗ 
  ████╗ ████║██╔══██╗██║ ██╔╝██║████╗ ████║██╔══██╗
  ██╔████╔██║███████║█████╔╝ ██║██╔████╔██║███████║
  ██║╚██╔╝██║██╔══██║██╔═██╗ ██║██║╚██╔╝██║██╔══██║
  ██║ ╚═╝ ██║██║  ██║██║  ██╗██║██║ ╚═╝ ██║██║  ██║
  ╚═╝     ╚═╝╚═╝  ╚═╝╚═╝  ╚═╝╚═╝╚═╝     ╚═╝╚═╝  ╚═╝
{C.RESET}
  {C.RED}Contribution Graph Spoofer  •  by: {C.BOLD}v{C.RESET}
  {C.DIM}backdated commits · quick · easy {C.RESET}
""")

def ask_int(v: str, default: int = 100) -> int:
	while True:
		vv = input(f"  {C.CYAN}›{C.RESET} {v} [default: {default}]: ").strip()
		if not vv : return default

		try:
			vvv=int(vv)
			if( vvv > 0 ): return vvv
			print(f"  {C.RED}✗{C.RESET} positive integer required")
		except ValueError: print(f"  {C.RED}✗{C.RESET} invalid number")

def ask_path(v: str, default: str = ".") -> str:
	while True:
		vv = input(f"  {C.CYAN}›{C.RESET} {v}: ").strip() or default
		if os.path.isdir(vv): return os.path.abspath(vv)
		print(f"  {C.RED}✗{C.RESET} directory does not exist")

def ask_str(v: str, default: str) -> str: return input(f"  {C.CYAN}›{C.RESET} {v} [{default}]: ").strip() or default

def random_dates(v: int) -> list[datetime]:
	vv = datetime.now() - timedelta(days=365)
	# sorted so the log looks normal
	return sorted( vv+timedelta(days=random.randint(0,364), seconds=random.randint(0,86399)) for _ in range(v) )

def run_quiet(v: list[str], cwd: str, env: dict|None=None) -> bool:
	try:
		vv = subprocess.run(v, cwd=cwd, env=env,
			stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=False)
		return vv.returncode==0
	except Exception: return False

def make_commits(v: str, filename: str, dates: list[datetime], msg: str) -> int:
	vv = os.path.join(v, filename)
	vvv,vvvv = 0, len(dates)

	open(vv, "a").close()   # make sure its there

	for d in dates:
		with open(vv,"a") as f: f.write(f"{d.isoformat()} · makima\n")

		if not run_quiet(["git", "add", filename], cwd=v): continue

		e = os.environ.copy()
		e["GIT_AUTHOR_DATE"] = e["GIT_COMMITTER_DATE"] = d.strftime("%Y-%m-%dT%H:%M:%S")

		if run_quiet(["git", "commit", "-m", msg, "--quiet"], cwd=v, env=e): vvv+=1

		# same line, gets overwritten
		p = int(vvv / vvvv * 100)
		b="█" * (p//4) + "░" * (25 - p//4)
		sys.stdout.write(f"\r  {C.GREEN}{b}{C.RESET}  {vvv}/{vvvv}  ({p}%)")
		sys.stdout.flush()

	print()
	return vvv

def main():
	banner()

	print(f"  {C.DIM}Configure run:{C.RESET}")
	v = ask_int("How many commits", default=100)
	vv = ask_path("paste git repository path")
	vvv= ask_str("File to edit", "makima.txt")

	print()
	print(f"  {C.YELLOW}▸{C.RESET} Generating {v} random dates in last 365 days…")
	vvvv = random_dates(v)

	print(f"  {C.YELLOW}▸{C.RESET} Writing commits…")
	ok=make_commits(vv, vvv, vvvv, "makima · contribution")

	if ok==0:
		print(f"\n  {C.RED}✗ No commits created. Is this a valid git repo?{C.RESET}")
		sys.exit(1)

	print(f"\n  {C.YELLOW}▸{C.RESET} Pushing to remote…")
	if run_quiet(["git","push"], cwd=vv): print(f"  {C.GREEN}✓{C.RESET} Pushed successfully")
	else:
		print(f"  {C.YELLOW}!{C.RESET} Push failed (or no remote). Commits are local.")

	print(f"""
  {C.GREEN}{C.BOLD}Done.{C.RESET}
  {ok} commits created in {C.CYAN}{vv}{C.RESET}
  Graph should update in a few minutes.

  {C.DIM}Tip: use a dedicated private repo for best results.{C.RESET}
  {C.DIM}Makima · by v {C.RESET}
""")

if __name__ == "__main__":
	try:
		main()
	except KeyboardInterrupt:
		print(f"\n  {C.RED}Aborted.{C.RESET}")
		sys.exit(130)
