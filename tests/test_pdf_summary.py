import json
import os

def test_summary_json_exists():
    """Test that summary.json file is created"""
    assert os.path.exists("summary.json"), "summary.json file not found"

def test_summary_has_required_fields():
    """Test that summary.json has all required fields"""
    with open("summary.json", "r") as f:
        data = json.load(f)
    
    assert "total_words" in data, "total_words field missing"
    assert "unique_words" in data, "unique_words field missing"
    assert "top_5_words" in data, "top_5_words field missing"

def test_top_5_words_format():
    """Test that top_5_words is a list with correct structure"""
    with open("summary.json", "r") as f:
        data = json.load(f)
    
    assert isinstance(data["top_5_words"], list), "top_5_words should be a list"
    assert len(data["top_5_words"]) <= 5, "top_5_words should have max 5 items"
    
    for item in data["top_5_words"]:
        assert "word" in item, "Each word entry should have 'word' field"
        assert "count" in item, "Each word entry should have 'count' field"
        assert isinstance(item["count"], int), "count should be an integer"

def test_word_counts_are_positive():
    """Test that all word counts are positive numbers"""
    with open("summary.json", "r") as f:
        data = json.load(f)
    
    assert data["total_words"] > 0, "total_words should be positive"
    assert data["unique_words"] > 0, "unique_words should be positive"
    
    for item in data["top_5_words"]:
        assert item["count"] > 0, f"Word '{item['word']}' should have positive count"

def test_unique_less_than_total():
    """Test that unique words count is less than or equal to total"""
    with open("summary.json", "r") as f:
        data = json.load(f)
    
    assert data["unique_words"] <= data["total_words"], \
        "unique_words should be less than or equal to total_words"

def test_json_is_valid():
    """Test that summary.json is valid JSON"""
    try:
        with open("summary.json", "r") as f:
            json.load(f)
        assert True
    except json.JSONDecodeError:
        assert False, "summary.json is not valid JSON"
