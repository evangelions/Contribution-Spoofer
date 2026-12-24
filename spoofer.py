#!/usr/bin/env python3
# makima - by v

import os, random, subprocess, sys
from datetime import datetime, timedelta

class C:
	RESET, BOLD, DIM = "\033[0m", "\033[1m", "\033[2m"
	GREEN, CYAN = "\033[32m", "\033[36m"
	YELLOW, RED = "\033[33m", "\033[31m"

def bn():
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
""")

def ai(v: str, default: int = 100) -> int:
	while True:
		vv = input(f"  {C.CYAN}›{C.RESET} {v} [default: {default}]: ").strip()
		if not vv : return default

		try:
			vvv=int(vv)
			if( vvv > 0 ): return vvv
			print(f"  {C.RED}✗{C.RESET} positive integer required")
		except ValueError: print(f"  {C.RED}✗{C.RESET} invalid number")

def ap(v: str, default: str = ".") -> str:
	while True:
		vv = input(f"  {C.CYAN}›{C.RESET} {v}: ").strip() or default
		if os.path.isdir(vv): return os.path.abspath(vv)
		print(f"  {C.RED}✗{C.RESET} directory does not exist")

def as_(v: str, default: str) -> str: return input(f"  {C.CYAN}›{C.RESET} {v} [{default}]: ").strip() or default

def rd(v: int) -> list[datetime]:
	vv = datetime.now() - timedelta(days=365)
	return sorted( vv+timedelta(days=random.randint(0,364), seconds=random.randint(0,86399)) for _ in range(v) )

def rq(v: list[str], cwd: str, env: dict|None=None) -> bool:
	try:
		vv = subprocess.run(v, cwd=cwd, env=env,
			stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=False)
		return vv.returncode==0
	except Exception: return False

def mc(v: str, filename: str, dates: list[datetime], msg: str) -> int:
	vv = os.path.join(v, filename)
	vvv,vvvv = 0, len(dates)

	open(vv, "a").close()

	for d in dates:
		with open(vv,"a") as f: f.write(f"{d.isoformat()} · makima\n")

		if not rq(["git", "add", filename], cwd=v): continue

		e = os.environ.copy()
		e["GIT_AUTHOR_DATE"] = e["GIT_COMMITTER_DATE"] = d.strftime("%Y-%m-%dT%H:%M:%S")

		if rq(["git", "commit", "-m", msg, "--quiet"], cwd=v, env=e): vvv+=1

		p = int(vvv / vvvv * 100)
		b="█" * (p//4) + "░" * (25 - p//4)
		sys.stdout.write(f"\r  {C.GREEN}{b}{C.RESET}  {vvv}/{vvvv}  ({p}%)")
		sys.stdout.flush()

	print()
	return vvv

def cl():
	os.system("cls" if os.name == "nt" else "clear")

def flush_input():
	try:
		import msvcrt
		while msvcrt.kbhit():
			msvcrt.getch()
	except ImportError:
		import termios
		termios.tcflush(sys.stdin, termios.TCIFLUSH)

def main():
	while True:
		bn()

		print(f"  {C.DIM}Configure run:{C.RESET}")
		v = ai("How many commits", default=100)
		vv = ap("paste git repository path")
		vvv= as_("File to edit", "makima.txt")

		print()
		print(f"  {C.YELLOW}▸{C.RESET} Generating {v} random dates in last 365 days…")
		vvvv = rd(v)

		print(f"  {C.YELLOW}▸{C.RESET} Writing commits…")
		ok=mc(vv, vvv, vvvv, "makima · contribution")

		if ok==0:
			print(f"\n  {C.RED}✗ No commits created. Is this a valid git repo?{C.RESET}")
			sys.exit(1)

		print(f"\n  {C.YELLOW}▸{C.RESET} Pushing to remote…")
		if rq(["git","push"], cwd=vv): print(f"  {C.GREEN}✓{C.RESET} Pushed successfully")
		else:
			print(f"  {C.YELLOW}!{C.RESET} Push failed (or no remote). Commits are local.")

		print()
		flush_input()
		while True:
			c = input(f"  {C.CYAN}›{C.RESET} Exit or Return to menu? [E/R]: ").strip().lower()
			if not c: continue
			if c in ("e", "exit", "q", "quit"):
				print(f"  {C.DIM}bye.{C.RESET}")
				sys.exit(0)
			if c in ("r", "return", "menu", "m"):
				cl()
				break
			print(f"  {C.RED}✗{C.RESET} type e or r")

if __name__ == "__main__":
	try:
		main()
	except KeyboardInterrupt:
		print(f"\n  {C.RED}Aborted.{C.RESET}")
		sys.exit(130)
