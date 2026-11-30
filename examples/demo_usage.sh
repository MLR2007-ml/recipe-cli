#!/usr/bin/env bash
python main.py --help
python main.py -i data/input.txt -o data/output.txt --slice-thickness 2.5 --marinade teriyaki --heat-temp 180 -v
python main.py -i data/input.txt --mode analyze --slice-thickness 5.0 --marinade soy
python main.py -i data/input.txt --mode stats