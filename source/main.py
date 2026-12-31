#! /usr/bin/python3
import argparse

import set as sett # ummm this works ig
import init as initt # umm this works ig
import parse

parser = argparse.ArgumentParser(prog="nimbus", description="Very cool static site generator.")
commands = parser.add_subparsers(dest="command", required=True)

build = commands.add_parser(
   "build",
    help="builds a .md file"
)
build.add_argument("file", help="the file you wish to build")

set = commands.add_parser(
   "set",
    help="configure options in the config file (conf.yaml)"
)

set.add_argument("option", help="option value containing the value")
set.add_argument("value", help="value to change")

init = commands.add_parser(
   "init",
    help="Init or re-init a repository"
)

init.add_argument("folder", help="the folder to init your nimbus page")

args = parser.parse_args()

if args.command == "set":
	option = "".join(map(str, args.option))
	value = "".join(map(str, args.value)) 
	sett.set(option, value)
elif args.command == "init":
	folder = "".join(map(str, args.folder))
	initt.init(folder)
elif args.command == "build":
	file = "".join(map(str, args.file))
	parse.parse(file)
else:
	parser.print_help()
