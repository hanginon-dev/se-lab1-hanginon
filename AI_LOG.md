# AI Usage Log

## Prompt 1 — `average(grades)` Function
- **Tool:** GitHub Copilot Chat (in VS Code)
- **Prompt:** `Write a Python function average(grades) that returns the average of a list of numbers.`
- **AI Output:** Generated `return sum(grades) / len(grades)` without checking for an empty list.
- **Verification:** Ran `python -m pytest` using `test_grades.py`. `test_normal_list` and `test_single_grade` passed, while `test_empty_list` failed with `ZeroDivisionError: division by zero`.
- **Action Taken:** Added a guard clause (`if not grades: return 0`) so an empty list returns `0` as required, and added a fourth custom test (`test_decimal_grades`) to verify floating-point inputs.