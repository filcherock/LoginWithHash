import hashlib as hl
import os

from db import *

db = DataBase()

def register(login: str, password: str):
    db.register(login, hl.sha256(password.encode()).hexdigest())

def login(login: str, password: str):
    if db.login(login, hl.sha256(password.encode()).hexdigest()):
        print(f'Welcome, {login}!')
    else:
        print('Unknown login or password!')

def main():
    while True:
        os.system('cls')
        variant = int(input("Login System\n- 1. Login\n- 2. Register\n- 3. Exit\nEnter [1/2/3]: "))
        if variant == 1:
            loginname = input("Enter login: ")
            passw = input("Enter password: ")
            login(loginname, str(passw))
            input()
        elif variant == 2:
            loginname = input("Enter login: ")
            passw = input("Enter password: ")
            register(loginname, str(passw))
            print('Done!')
            input("")
        elif variant == 3:
            break

if __name__ == '__main__':
    main()