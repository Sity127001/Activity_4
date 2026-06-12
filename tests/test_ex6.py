
import pandas as pd

from src.exercises.ex6 import fun_total_goals


def test_fun_total_goals():
    data = pd.DataFrame(
        {
            "FTHG": [2, 1, 3],
            "FTAG": [1, 0, 2]
        }
    )

    home_goals, away_goals, total_goals = fun_total_goals(data)

    assert home_goals == 6
    assert away_goals == 3
    assert total_goals == 9
