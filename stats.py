def get_num_words(file_path):
        with open(file_path) as f:
            file_contents = f.read()
            words = file_contents.split()
            return len(words)
        



def get_letter_count(file_path):
      with open(file_path) as f:
            file_words = f.read()
            word_count = file_words.lower()
            counts = {} 
            for i in word_count:
                  if i in counts:
                        counts[i] += 1
                  else:
                        counts[i] = 1
            return counts
      
def create_list(num_letters):
      dic_list = []
      for char, count in num_letters.items():
            if char.isalpha():
                  dic_list.append({"char": char, "num": count})
      return dic_list
      
def sort_on(items):
 return items["num"]
            
            

      