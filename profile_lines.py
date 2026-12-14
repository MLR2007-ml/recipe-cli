from line_profiler import LineProfiler
from src.recipecli.factories import create_slicer

ingredients = ["курица", "лук", "морковь", "картофель"]

slicer = create_slicer(2.0)

profiler = LineProfiler()
profiled_slicer = profiler(slicer)

for i in range(1000):
    profiled_slicer(ingredients)

profiler.print_stats() # выводит статистику по времени выполнения каждой строки функции