my_str = 'Hello world'

print('Hello' in my_str)  # True
print('hey' in my_str)    # False
print('hi' in my_str)    # False
print('e' in my_str)  # True
print('f' in my_str)  # False

print(len(my_str))  # 11

print(my_str[0])  # H
print(my_str[6])  # w

print(my_str[-1])  # d
print(my_str[-2]) # l

greeting = 'hi'
greeting = 'hello'
print(greeting) # hello

my_str_1 = 'Hello'
my_str_2 = "World"

str_plus_str = my_str_1 + ' ' + my_str_2
print(str_plus_str) # Hello World

name = 'John Doe'
age = 26

name_and_age = name  # Start with the name
name_and_age += str(age)  # Append the age as string

print(name_and_age)  # John Doe26

my_str = 'Hello world'
print(my_str[1:4]) # ell

my_str = 'hello world'

uppercase_my_str = my_str.upper()
print(uppercase_my_str)  # HELLO WORLD

my_str = 'Hello World'

lowercase_my_str = my_str.lower()
print(lowercase_my_str)  # hello world

my_str = '  hello world  '

trimmed_my_str = my_str.strip()  # Remove leading and trailing whitespace
print(trimmed_my_str)  # "hello world"

my_str = 'hello world'

replaced_my_str = my_str.replace('hello', 'hi')
print(replaced_my_str)  # hi world

my_str = 'hello world'

split_words = my_str.split()
print(split_words)  # ['hello', 'world']

my_list = ['hello', 'world']

joined_my_str = ' '.join(my_list)
print(joined_my_str)  # hello world

my_str = 'hello world'

starts_with_hello = my_str.startswith('hello')
print(starts_with_hello)  # True

my_str = 'hello world'

ends_with_world = my_str.endswith('world')
print(ends_with_world)  # True

my_str = 'hello world'

world_index = my_str.find('world')
print(world_index)  # 6

my_str = 'hello world'

o_count = my_str.count('o')
print(o_count)  # 2

my_str = 'hello world'

capitalized_my_str = my_str.capitalize()
print(capitalized_my_str)  # Hello world

my_str = 'hello world'

is_all_upper = my_str.isupper()
print(is_all_upper)  # False

my_str = 'hello world'

is_all_lower = my_str.islower()
print(is_all_lower)  # True

my_str = 'hello world'

title_case_my_str = my_str.title()
print(title_case_my_str)  # Hello World