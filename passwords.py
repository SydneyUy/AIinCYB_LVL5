'''
password strength checker

user inputs a password (user can type in the input and receive items as long as the input is not 'Q')

program will check if the password has the following:
-if the password is found in the toppasswords.txt
-if the password is found in wordlist.txt
(if found then the strength is = to 0)

FUNCTIONS:
word_in_file
word_has_character
word_compelixity
password_strength
'''

def word_in_file(word, filename, case_sensitive=False):
  with open(filename, 'r', encoding="utf-8") as f:
   for line in f:
      line_stripped = line.strip()
      if case_sensitive:
       if word == line_stripped:
           return True
      else:
        if word.lower() == line_stripped.lower():
          return True
  return False


def word_has_character(word, character_list):
  count = 0
  for char in word:
    '''Code here was made by AI ^^'''
    if char in character_list:
      count += 1
      '''Code here was made by AI ^^'''
  return count

def word_complexity(word): 
    '''Code here was made by AI ^^'''
    LOWER = "abcdefghijklmnopqrstuvwxyz"
    UPPER = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    DIGITS = "0123456789"
    SPECIAL = "!@#$%^&*()-_=+[]{}|;:'\",.<>?/`~"

    complexity = 0
    if any(c in LOWER for c in word):
        complexity += 1
    if any(c in UPPER for c in word):
        complexity += 1
    if any(c in DIGITS for c in word):
        complexity += 1
    if any(c in SPECIAL for c in word):
        complexity += 1
    '''Code here was made by AI ^^'''
    return complexity


def password_strength(password, min_length=10, strong_length=15):
 if word_in_file(password, "wordlist.txt", case_sensitive=False):
   return 0
 
 if word_in_file(password, "toppasswords.txt", case_sensitive=True):
   return 0

 complexity = word_complexity(password)

 if len(password) < min_length:
   return 1
 if complexity < 2:
   return 2
 elif complexity == 2:
   return 3
 elif complexity == 3 and len(password) >= strong_length:
   return 4
 elif complexity == 4 and len(password) >= strong_length:
   return 5

def main():
  password = input("Enter a password (press Q to exit the program): ")
  while password.lower() != 'q':
    strength = password_strength(password)
    print(f"The password '{password}' is a strength of {strength}.")
    password = input("Enter a password: ")
  if password.lower() == 'q':
     print("Exiting the program.")

if __name__ == "__main__":
    main()