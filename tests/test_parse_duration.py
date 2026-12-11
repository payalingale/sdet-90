from parse_duration import parse_duration
import pytest


@pytest.mark.parametrize('text,expected',[("1500ms", 1500),('2s',2000),('2S',2000),("1.5s", 1500)])
def test_parse_duration_valid(text,expected):
    assert parse_duration(text) == expected
    
@pytest.mark.parametrize('text',["2 s","1e3ms","infs", "nans","2sms",'2.5ms',"1_000ms","0.0001s"])
def test_parse_duration_rejection(text):
    with pytest.raises(ValueError):
        parse_duration(text)
