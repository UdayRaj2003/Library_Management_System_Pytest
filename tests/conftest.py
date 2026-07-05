import pytest
from library import Book

@pytest.fixture
def sample_book(): 
    
    return Book(
        1,
        "The Great Gatsby",
        "F. Scott Fitzgerald",
        10
    )