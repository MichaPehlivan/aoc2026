import time

import day1
import day2

now = time.time()

day1_1 = day1.part1()
print(f"day 1 part 1 = {day1_1} time: {time.time() - now}")
now = time.time()
day1_2 = day1.part2()
print(f"day 1 part 2 = {day1_2} time: {time.time() - now}")
now = time.time()

day2_1 = day2.part1()
print(f"day 2 part 1 = {day2_1} time: {time.time() - now}")
now = time.time()
day2_2 = day2.part2()
print(f"day 2 part 2 = {day2_2} time: {time.time() - now}")
now = time.time()
