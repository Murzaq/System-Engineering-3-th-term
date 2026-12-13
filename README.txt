Лабораторная работа №1 — цифровая тень системы поддержки геймификации.

Основные файлы:
- task_1_report.docx — отчёт;
- emulator.py — эмулятор;
- experiment_plan.csv — план из 240 экспериментов;
- dataset_raw.csv — исходный датасет;
- dataset_clean.csv — очищенный датасет;
- data_dictionary.docx / .csv — словарь данных;
- cleaning_log.csv — журнал очистки;
- descriptive_statistics.csv — описательная статистика;
- figure_*.png — графики.

Запуск эмулятора:
    from emulator import simulate_system
    p = {"tasks": 12, "points": 45, "achievements": 8,
         "difficulty": 5, "initial_activity": 70}
    print(simulate_system(p, seed=42))


