import stats
import sys

def main ():
      if len(sys.argv) < 2:
            print("Usage: python3 main.py <path_to_book>")
            sys.exit(1)
      book_path = sys.argv[1]
      print("============ BOOKBOT ============")
      print(f"Analyzing book found at {book_path}")
      print("----------- Word Count ----------")
      num_words = stats.get_num_words(book_path)
      print(f"Found {num_words} total words")
      print("--------- Character Count -------")
      num_letters = stats.get_letter_count(book_path)
      new_list = stats.create_list(num_letters)
      new_list.sort(reverse=True, key=stats.sort_on)
      for item in new_list:
            print(f'{item["char"]}: {item["num"]}')
      print("============= END ===============")
      


      
      
      
      


main()
