import pytest
from presidio_anonymizer.sample import  sample_run_anonymizer

@pytest.mark.parametrize(
    "text, start, end",
    [
        ("My name is Bond.",11,15)
    ],
)
def test_sample_run_anonymizer(text,start,end):
    result = sample_run_anonymizer(text,start,end)
    assert result.text == "My name is BIP."
    assert len(result.items) == 1
    assert result.items[0].start == 11
    assert result.items[0].end == 14