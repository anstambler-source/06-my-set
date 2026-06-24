from hand_made_decorator import my_logger

@my_logger
def hello(name = 'World'):
    """This function say hello to someone."""
    return f'Hello {name}!'

greet = hello

print(greet('John'))

def apply_callback(callback, name):
    return callback(name)

print(apply_callback(hello, 'Peter'))

def get_greeter(greeting):
    def greet(name):
        return f'{greeting}, {name}!'
    return greet

greet_aloha = get_greeter('Aloha')
print(greet_aloha('Alice'))

# Closure
nickname = 'Jose'

def greeting():
    # nickname = 'Peter'
    def fn1():
        # nickname = 'John'
        print(nickname)
    return fn1

nickname = 'Rabindranate'
hello1 = greeting()
hello1()

# hello2 = my_logger(hello)
# print(hello2())
print(hello())
print(hello.__doc__)