from abc import ABC, abstractmethod
import datetime


class Logger(ABC):
    @abstractmethod
    def log(self, msg):
        pass


class FileLogger(Logger):
    def log(self, msg):
        with open("log.txt", "a") as f:
            f.write(msg + "\n")


class ConsoleLogger(Logger):
    def log(self, msg):
        print(msg)


class ErrorLogger(ConsoleLogger):
    def log(self, msg):
        super().log(f"[ERROR {datetime.datetime.now()}] {msg}")


logger = ErrorLogger()
logger.log("Xatolik yuz berdi")
