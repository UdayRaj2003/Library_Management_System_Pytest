import pytest
from library import Book



@pytest.mark.smoke
@pytest.mark.regression
def test_book_id(sample_book):
    assert sample_book.id == 1


@pytest.mark.parametrize(
    "copies, expected_result, expected_remaining",
    [
        (10, True, 9),
        (5, True, 4),
        (1, True, 0), 
    ]
) 

def test_borrow(copies, expected_result, expected_remaining): 
    
    book = Book(
        1,
        "The Great Gatsby",
        "F. Scott Fitzgerald",
        copies
    )

    result = book.borrow()

    assert result is expected_result
    assert book.copies == expected_remaining

@pytest.mark.smoke
def test_book_creation(sample_book):
    
    assert sample_book.id==1
    assert sample_book.title=="The Great Gatsby"
    assert sample_book.author=="F. Scott Fitzgerald"
    assert sample_book.copies==10

@pytest.mark.regression
def test_borrow_success(sample_book): 
    result = sample_book.borrow()

    assert result is True
    assert sample_book.copies == 9


# def test_borrow_last_copy(sample_book):
     
#     assert sample_book.borrow() is True
#     assert sample_book.copies == 0
 
def test_borrow_out_of_stock():
    book = Book(
        1,
        "The Great Gatsby",
        "F. Scott Fitzgerald",
        0
    )

    with pytest.raises(ValueError, match="Book Out of Stock"):
        book.borrow()

