from abc import ABC, abstractmethod
import sys

class Calculator:
    def __init__(self):
        self.LIMIT_HOURS = 24
        self.NETWORK_TIME = 0
        self.MESSAGING_TIME = 0
        self.VIDEOGAMES_TIME = 0
        self.STREAMING_TIME = 0

    def run_app(self):
        print("Actividad uno Tecmilenio. Moises Baldenegro Melendez.")
        print("Inicio aplicacion")
        print("Bienvenido, vamos a hacer un analisis del tiempo que dedicas a plataformas digitales")
        
        while True:
            print("¿Quieres continuar? (s/n)")
            answer = input().lower()
            if answer == "s":
                print("Excelente, Vamos a empezar.")
                break
            elif answer == "n":
                print("Entendido. Saliendo de la aplicación.")
                sys.exit()
            else:
                print("La opcion que legiste es invalida")

    def social_networks_time_request(self):
           return self.__get_time_request("redes sociales como instagram, tiktok o similares")

    def messaging_time_request(self):
            return self.__get_time_request("whatsapp o telegram o similares")
        
    def videogames_time_request(self):
            return self.__get_time_request("jugar videojuegos?")
        
    def streaming_time_request(self):
            return self.__get_time_request("Netflix o Disney+ o similares")
    
    def __get_time_request(self, activity_type):
         SUMMARY_VALUE = self.STREAMING_TIME + self.NETWORK_TIME + self.VIDEOGAMES_TIME + self.MESSAGING_TIME
         while True:
            try:
                print(f"Cuanto tiempo dedicas a {activity_type}?")
                time = float(input())
                if time < 0:
                     print("Ingresa un numero positivo.")
                     continue
                elif time > self.LIMIT_HOURS:
                     print("No puedes ingresar un numero mayor a 24 horas.")
                     continue
                elif time + SUMMARY_VALUE > self.LIMIT_HOURS:
                     print("La catidad de horas ingresadas supera las 24 horas del dia.")
                     break
                return time
            except ValueError:
                 print("Entrada no reconocida.")
              
    def set_time(self, id, value):
         print(id)
         print(value)
         if id == 1:
              self.NETWORK_TIME = value
         elif id == 2:
              self.MESSAGING_TIME = value
         elif id == 3:
              self.VIDEOGAMES_TIME = value
         elif id == 4:
              self.STREAMING_TIME = value
         else:
              print(f"El id: {id} no es valido.")
              

    def clean_data(self, value: int):
        if value == 1:
            self.NETWORK_TIME = 0
        elif value == 2:
            self.MESSAGING_TIME = 0
        elif value == 3:
            self.VIDEOGAMES_TIME = 0
        elif value == 4:
            self.STREAMING_TIME = 0    

    def print_report(self):
        print(f"Actividad registrada:")
        print(f"Horas de redes sociales: {self.NETWORK_TIME}")
        print(f"Horas de mensajeria: {self.MESSAGING_TIME}")
        print(f"Horas de video juegos: {self.VIDEOGAMES_TIME}")
        print(f"Horas de plataformas de streaming: {self.STREAMING_TIME}")

class Command(ABC):
    def __init__(self, calculator: Calculator, activity_id: int):
        self._calculator = calculator
        self._activity_id = activity_id
        self._prev_value = 0.0

    @abstractmethod
    def execute(self):
        pass

    def undo(self):
         self._calculator.set_time(self._activity_id, self._prev_value)
         print(f"Se reestablecio el valor de la actividad { self._activity_id } con el valor {self._prev_value}")

class SocialNetworksRequest(Command):
        def execute(self):
           self._prev_value = self._calculator.NETWORK_TIME
           current_value = self._calculator.social_networks_time_request()
           self._calculator.NETWORK_TIME += current_value


class MessagingRequest(Command):
        def execute(self):
            self._prev_value = self._calculator.MESSAGING_TIME
            current_value = self._calculator.messaging_time_request()
            self._calculator.MESSAGING_TIME += current_value

class VideoGamesRequest(Command):
        def execute(self):
            self._prev_value = self._calculator.VIDEOGAMES_TIME
            current_value = self._calculator.videogames_time_request()
            self._calculator.VIDEOGAMES_TIME += current_value
            
class StreamingRequest(Command):
        def execute(self):
            self._prev_value = self._calculator.STREAMING_TIME
            current_value = self._calculator.streaming_time_request()
            self._calculator.STREAMING_TIME += current_value
            
class CalculatorManager:
    def __init__(self, calculator: Calculator):
          self._calculator = calculator
          self._command_history = []
          
    def execute(self, command: Command):
        command.execute()
        self._command_history.append(command)

    
    def undo(self):
        if not self._command_history:
             print("No existe un estado anterior")
             return
        last_command = self._command_history.pop()
        last_command.undo()
         
def main():
    calculator = Calculator()
    manager = CalculatorManager(calculator)
    calculator.run_app()
  
    while True:
        print("Acciones:")
        print("1: Agregar horas de redes sociales.")
        print("2: Agregar horas de mensajeria.")
        print("3: Agregar horas de jugar videojuegos.")
        print("4: Agregar horas de visualizaion de servicios de streaming.")
        print("5: Imprimir reporte.")
        print("6: Deshacer accion.")
        print("7: Salir de la aplicacion.")

        answer = int(input())
        if answer == 1:
            command = SocialNetworksRequest(calculator, 1)
            manager.execute(command)
        elif answer == 2:
             command = MessagingRequest(calculator, 2)
             manager.execute(command)
        elif answer == 3:
             command = VideoGamesRequest(calculator, 3)
             manager.execute(command)
        elif answer == 4:
             command = StreamingRequest(calculator, 4)
             manager.execute(command)
        elif answer == 5:
             calculator.print_report()  
        elif answer == 6:
             manager.undo()
        elif answer == 7:
             sys.exit()
        else:
             print("La opcion no es valida. intentalo de nuevo.")

main()
        
          

    
        
