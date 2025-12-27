import pytest
from hypothesis import given, strategies as st

def test_collect_data():
 driver = setup_selenium()
 data = collect_data(driver,'https://twitter.com/search?q=transporte%20publico%20Bogota&src=typed_query')
 driver.quit()
 assert len(data) > 0

@given(st.lists(st.text()))
def test_analyze_data(data):
 issues = analyze_data(data)
 assert isinstance(issues, dict)
 
@given(st.dictionaries(st.text(), st.integers()))
def test_propose_optimizations(issues):
 optimizations = propose_optimizations(issues)
 assert isinstance(optimizations, list)
 
if __name__ == "__main__":
 pytest.main()
