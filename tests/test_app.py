from src.app.main import create_app
from src.config import UNIVERSE


def test_home_page_names_the_three_series():
    page = str(create_app().layout)
    assert all(series.name in page for series in UNIVERSE)
