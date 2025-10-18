import os,sys
from dotenv import load_dotenv, find_dotenv
import datetime,logging

load_dotenv(find_dotenv())


class Commands:

    def __init__(self):
        self.default_directory = os.getenv("DEFAULT_DIR")
        self.logger = setup_logger()
        self.commands_dict = {
                "0":sys.exit,
                "1":[print, "args"],
                "2":[self.makefile, "args"],
                "3":[self.deletefile, "args"],
                "4":[self.openfile, "args"] 
                            }
        
        self.commands_for_user = {
                "0":"Выход",
                "1":"Печать в консоль",
                "2":"Создание файла",
                "3":"Удаление файла",
                "4":"Открытие файла" 
                            }



    def makefile(self, filename):
        filepath = f"{self.default_directory}\{filename}"
        if not os.path.exists(filepath):
            with open(filepath, 'w') as f:
                pass
            self.logger.info(f"Создан файл {filename} по пути{filepath}")
        else: print("Такой файл уже есть")

    def deletefile(self, filename):
        filepath = f"{self.default_directory}\{filename}"
        if os.path.exists(filepath):
            os.remove(filepath)
            self.logger.info(f"Удалён файл {filename} по пути{filepath}")
        else: print("Такого файла нет")

    def openfile(self, filename):
        filepath = f"{self.default_directory}\{filename}"
        if os.path.exists(filepath):
            with open(filepath, 'a+') as f:
                for line in f:
                    print(line.strip())
                f.write(f"\n{input()}")
            
        else: print("Такого файла нет")

    def command_iputter(self):
        for i in self.commands_for_user:
            print(f"{i} -----> {self.commands_for_user[i]}")
        print("\n")
        while True:
            command = input("Введите команду: ")
            if command in self.commands_dict:
                if type(self.commands_dict[command]) == list:
                    argue = input("Введите значение:")
                    self.commands_dict.get(command)[0](argue)
                else:
                    self.commands_dict.get(command)()
            else: "Неправильная команда"



def LogIn():
    logger = setup_logger()
    Users = dict(item.split('=') for item in os.getenv("USERS").split())

    while True:
        login = input()
        password = input()
        if login in Users and Users.get(login) == password:
            print("Вы успешно вошли!\n")
            logger.info(f"Пользователь {login} вошёл в систему")
            break
        else: print("Неправильные данные, попробуйте ещё раз")

def setup_logger():
    logger = logging.getLogger('my_app')

    if logger.handlers:
        logger.handlers.clear()
    
    logger.setLevel(logging.INFO)
    logger.propagate = False
    
    file_handler = logging.FileHandler('app.log', encoding='utf-8', mode='a')
    
    formatter = logging.Formatter(
        fmt='%(asctime)s - %(levelname)s - %(message)s',
        datefmt='%H:%M/%d-%m-%Y'
    )
    file_handler.setFormatter(formatter)
    
    logger.addHandler(file_handler)
    return logger

if __name__ == "__main__":
    cm = Commands()

    LogIn()
    cm.command_iputter()

