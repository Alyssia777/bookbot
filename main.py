import sys
from stats import book_report
from stats import word_report
if len(sys.argv) == 3 and sys.argv[1] == "--words":
    word_report(sys.argv[2])
    sys.exit(0)
elif len(sys.argv) != 2:
    print("Usage: python3 main.py <path_to_book>")
    sys.exit(1)
else: book_report(sys.argv[1])