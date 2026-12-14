import timeit

from src.recipecli.factories import (
    create_slicer,
    create_marinator,
    create_heater
)

ingredients = ["курица", "лук", "морковь", "картофель"]

slicer = create_slicer(2.0)
marinator = create_marinator("соевый")
heater = create_heater(180)

t1 = timeit.timeit(lambda: slicer(ingredients), number=1000) 
t2 = timeit.timeit(lambda: marinator(ingredients), number=1000)
t3 = timeit.timeit(lambda: heater(ingredients), number=1000)

print(f"Нарезка: {t1:.6f} сек.")
print(f"Маринование: {t2:.6f} сек.")
print(f"Нагрев: {t3:.6f} сек.")