import unittest

from debugging.closure_3 import (
    create_slicer,
    create_marinator,
    create_heater,
    create_pipeline,
    Recipe,
    CookingPipeline
)


class TestDebugging(unittest.TestCase): # unittest.TestCase - базовый класс для создания тестов

    # Баг 1. Нарезка
    def test_slicer(self):
        slicer = create_slicer(2.0)
        result = slicer(["морковь"])
        self.assertEqual(result, ["морковь_sliced_2.0mm"]) # равны ли значения

    # Баг 2. Маринование
    def test_marinator(self):
        marinator = create_marinator("соевый")
        result = marinator(["курица", "лук"])
        self.assertEqual(result, ["курица_in_соевый", "лук_in_соевый"])

    # Баг 3. Нагрев
    def test_heater(self):
        heater = create_heater(180)
        result = heater(["курица"])
        self.assertEqual(result, ["курица_heated_180C"])

    # Баг 4. Порядок операций
    def test_pipeline(self):
        pipeline = create_pipeline([
            create_slicer(2.0),
            create_marinator("соевый"),
            create_heater(180),
            create_slicer(5.0)
        ])
        result = pipeline(["морковь"])
        self.assertEqual(result, [
            "морковь_sliced_2.0mm_in_соевый_heated_180C_sliced_5.0mm"
        ])

    # Баг 5. Независимость истории
    def test_history(self):
        recipe1 = Recipe(["курица"])
        recipe2 = Recipe(["курица"])

        recipe1(create_slicer(2.0))

        self.assertEqual(recipe1.history(), ["slicer(2.0mm)"])
        self.assertEqual(recipe2.history(), [])

    # Баг 6. Отображение ингредиентов
    def test_str(self):
        recipe = Recipe(["курица", "лук", "морковь", "картофель"])
        result = str(recipe)

        self.assertIn("курица", result) # содержится ли в строке
        self.assertIn("лук", result)
        self.assertIn("морковь", result)
        self.assertNotIn("картофель", result) # не содержится ли в строке
        self.assertIn("... и ещё 1", result)

    # Баг 7. Возвращаемый результат
    def test_process(self):
        pipeline = CookingPipeline([create_heater(180)])
        result = pipeline.process(["курица"])

        self.assertIsInstance(result, list) # является ли результат списком
        self.assertEqual(result, ["курица_heated_180C"])


if __name__ == "__main__":
    unittest.main() # запускает тестирование