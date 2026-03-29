

def count_vowels(text):
    vowels='aeiou'
    count=0

    for char in text:
        if char.lower() in vowels:
            count+=1
    return count



def count_digits(text):
    count=0

    for char in text:
        if char.isdigit():
            count+=1
    return count


def count_uppercase(text):
    count=0

    for char in text:
        if char.isupper():
            count+=1
    return count


def reverse_text(text):
    result = ''

    for char in text:
        result= char+result
    return result


def has_space(text):

    for char in text:
        if char == ' ':
            return True
    return False

def count_consonants(text):
    vowels = 'aeiou'
    count = 0

    for char in text:
        if char.isalpha() and char.lower() not in vowels:
            count += 1
    return count

def text_length(text):
    return len(text)

def count_words(text):
    words = text.split()
    return len(words)

def clean_text(text):
    result= text.strip().lower()
    return result


def only_digits(text):
    result = ''

    for char in text:
        if char.isdigit():
            result += char
    return result

def is_palindrome(text):
    result=''

    for char in text:
        result= char + result

    return text==result






text = input('Enter text: ')
choice= ''

while choice!='0':
    print('1 - Length')
    print('2 - Words')
    print('3 - Vowels')
    print('4 - Consonants')
    print('5 - Digits')
    print('6 - Reversed')
    print('7 - Uppercase')
    print('8 - Has space')
    print('9 - Clean text')
    print('10 - Only digits')
    print('11 - Is palindrome')
    print('0 - Exit')


    choice=input('Choose option: ')

    if choice == '1':
        print('Length:', text_length(text))
    elif choice == '2':
        print('Words:', count_words(text))
    elif choice == '3':
        print('Vowels:', count_vowels(text))
    elif choice == '4':
        print('Consonants:', count_consonants(text))
    elif choice == '5':
        print('Digits:', count_digits(text))
    elif choice == '6':
        print('Reversed:', reverse_text(text))
    elif choice == '7':
        print('Uppercase:', count_uppercase(text))
    elif choice == '8':
        print('Has space:', has_space(text))
    elif choice == '9':
        print('Clean text:', clean_text(text))
    elif choice == '10':
        print('Only digits:', only_digits(text))
    elif choice == '11':
        print('Is palindrome:', is_palindrome(text))
    elif choice == '0':
        print('Goodbye')
    else:
        print('Invalid choice')






