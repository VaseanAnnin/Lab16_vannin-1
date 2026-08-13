"""
Program: Ohio Unemployment Data Visualization

Author: Vasean Anin

Purpose: This program reads the OHRU.csv file which contains Ohio's unemployment rate and parses the data
to crete a time-series line with mathplotlib

Date: August 12, 2026

"""

import matplotlib.pyplot
import csv
import datetime

dates = []
unemployment_rates = []

file_name = 'Ohio Unemployment Rate.csv'

with open(file_name, newline="") as file:
    reader = csv.reader(file)

    for i, row in enumerate(reader):
        if i == 0:
            print("Header:", row)
            continue
        try:
            date = datetime.datetime.strptime(row[0], "%Y-%m-%d")
            unemployment_rate = float(row[1])
        except ValueError:
            continue

        dates.append(date)
        unemployment_rates.append(unemployment_rate)
