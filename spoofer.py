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
