import sys 
from abc import ABC, abstractmethod

class Biller:
    def __init__(self):
        self.CHILDREN_TICKET_PRICE = 30
        self.ADULT_TICKET_PRICE = 45 
        self.CHILDREN_UNDER_3_TICKET_PRICE = 0
        self.SELECTED_TICKET = 0
        self.SALES_TICKETS = 0
        self.TOTAL_MOUNT_SALES = 0
        self.DISCOUNT_OLDER_ADULTS = 0.88
        self.STUDENT_DISCOUNT = 0.90
        self.TEACHER_DISCOUNT = 0.90
        self.CURRENT_TICKET_PRICE = 0

    def show_prices(self):
          print("Los precios de los boles son")
          print("boleto de adulto ($45)")
          print("boleto de menor de edad ($30)")
          print("boleto de niño menor de 3 años (Gratis)")
          print("hay descuento para adultos mayores del 12 porciento, y tambien un 10 porciento de decuento para profesores y alumnos.")

    def run_app(self):
          input_value = input().lower()
          return input_value
           
    def get_price(self):
        print("Selecciona el tipo de boleto que quieres comprar?")
        print("1. Boleto para menores de edad ($30)")
        print("2. Boleto para mayores de edad ($45)")
        print("3. Boleto para niños menores de 3 años (Gratis)")
        while True:
            value = int(input())
            try:
                if value == 1:
                        self.SELECTED_TICKET = self.CHILDREN_TICKET_PRICE
                        break
                elif value == 2:
                        self.SELECTED_TICKET = self.ADULT_TICKET_PRICE
                        break
                elif value == 3:
                        self.SELECTED_TICKET = self.CHILDREN_UNDER_3_TICKET_PRICE   
                        break                
                else: 
                        print("Opcion no valida")
            except ValueError:
                    print("Opcion invalida.")

    def show_selected_ticket_type(self):
          print(f"Seleccionaste el boleto {self.SELECTED_TICKET}")
          
    def reset_state(self):
        self.SELECTED_TICKET = 0
        self.CURRENT_TICKET_PRICE = 0

    def complete_sell(self):
         print("==============================")
         print("Venta completada. exitosamente")
         print("==============================")
         self.SALES_TICKETS += 1
         self.TOTAL_MOUNT_SALES += self.CURRENT_TICKET_PRICE

    def show_price_with_discount(self):
        print(f"El precio del boleto con descuento es: ${self.CURRENT_TICKET_PRICE}")

    def apply_discount(self):
         while True :
            if self.SELECTED_TICKET == 0:
                break
            print("Selecciona el tipo de descuento que quieres aplicar")
            print("1. Descuento para adultos mayores (12%)")
            print("2. Descuento para estudiantes (10%)")
            print("3. Descuento para profesores (10%)")
            print("4. No aplicar descuento")
            try:
                value = int(input())
                if value == 1:
                    self.CURRENT_TICKET_PRICE = self.SELECTED_TICKET * self.DISCOUNT_OLDER_ADULTS
                    break
                elif value == 2:
                    self.CURRENT_TICKET_PRICE = self.SELECTED_TICKET * self.STUDENT_DISCOUNT
                    break
                elif value == 3:
                    self.CURRENT_TICKET_PRICE = self.SELECTED_TICKET * self.TEACHER_DISCOUNT
                    break
                elif value == 4:
                    self.CURRENT_TICKET_PRICE = self.SELECTED_TICKET
                    break
                else:
                    print("Opcion no valida")
            except ValueError:
                print("Entrada no reconocida.")

    def show_sales_report(self):
         print("==============================================================")
         print("                         Reporte de Ventas                    ")
         print("==============================================================")
         print(f"Total de boletos vendidos en el dia: {self.SALES_TICKETS}")
         print(f"Monto total de ventas en la sesion: ${self.TOTAL_MOUNT_SALES}")
         print("==============================================================")

class Command(ABC):
    def __init__(self, biller: Biller): 
        self._biller = biller
    
    @abstractmethod
    def execute(self):
          pass

class RunAppCommand(Command):
      def __init__(self, biller: Biller):
            super().__init__(biller)

      def execute(self):
        self._biller.run_app()

class GetPriceCommand(Command):
     def __init__(self, biller: Biller):
          super().__init__(biller)
    
     def execute(self):
          self._biller.get_price()

class ShowPriceSelected(Command):
       def __init__(self, biller: Biller):
          super().__init__(biller)
    
       def execute(self):
          self._biller.show_selected_ticket_type()

class ShowTicketPrices(Command):
       def __init__(self, biller: Biller):
          super().__init__(biller)
    
       def execute(self):
          self._biller.show_prices()

class ResetStateCommand(Command):
       def __init__(self, biller: Biller):
          super().__init__(biller)
    
       def execute(self):
          self._biller.reset_state()

class CompleteSellCommand(Command):
       def __init__(self, biller: Biller):
          super().__init__(biller)

       def execute(self):
          self._biller.complete_sell()

class ApplyDiscountCommand(Command):
       def __init__(self, biller: Biller):
          super().__init__(biller)

       def execute(self):
          self._biller.apply_discount()

class ShowPriceWithDiscountCommand(Command):
       def __init__(self, biller: Biller):
          super().__init__(biller)

       def execute(self):
          self._biller.show_price_with_discount()

class ShowSalesReport(Command):
     def __init__(self, biller):
          super().__init__(biller)
    
     def execute(self):
          self._biller.show_sales_report()
    
class MuseumObregonManager:
     def __init__(self, run: Command, get_prices: Command, show_selected_ticket: Command, show_prices: Command, reset_state: Command, complete_sell: Command, apply_discount: Command, show_price_with_discount: Command, show_sales_report: Command):
          self._run = run
          self._get_price = get_prices
          self._show_ticket = show_selected_ticket
          self._show_prices = show_prices
          self._reset_state = reset_state
          self._complete_sell = complete_sell
          self._apply_discount = apply_discount
          self._show_price_with_discount = show_price_with_discount
          self._show_sales_report = show_sales_report

     def run_app(self):
        self._run.execute()         
          
     def get_price(self):
        self._get_price.execute()

     def show_ticket(self):
        self._show_ticket.execute()

     def show_prices(self):
          self._show_prices.execute()

     def reset_state(self):
          self._reset_state.execute()

     def complete_sell(self):
          self._complete_sell.execute()

     def apply_discount(self):
          self._apply_discount.execute()
     
     def show_price_with_discount(self):
          self._show_price_with_discount.execute()
     
     def show_sales_report(self):
          self._show_sales_report.execute()

def main():
     biller = Biller()
     run_command = RunAppCommand(biller)
     get_price_command = GetPriceCommand(biller)
     show_selected_ticket_command = ShowPriceSelected(biller)
     show_prices_command = ShowTicketPrices(biller)
     reset_state_command = ResetStateCommand(biller)
     complete_sell_command = CompleteSellCommand(biller)
     apply_discount_command = ApplyDiscountCommand(biller)
     show_price_with_discount_command = ShowPriceWithDiscountCommand(biller)
     show_sales_report_command = ShowSalesReport(biller)

     manager = MuseumObregonManager(run_command, get_price_command, show_selected_ticket_command, show_prices_command, reset_state_command, complete_sell_command, apply_discount_command, show_price_with_discount_command, show_sales_report_command)
     print("*************************************************************")
     print("** Actividad 2. Moises Baldenegro Melendez.                **")
     print("** Tecmilenio GDL Sur. 20-Agosto-2025                      **")
     print("** Bienvenido a la aplicacion de ventas del museo Obregon  **")
     print("*************************************************************")
     while True:
        print("===================================")
        print(" *        Menu Principal         * ")
        print("===================================")
        print("S - Vender una entrada")
        print("M - Mostrar precios de boletos")
        print("R - Mostrar reporte de ventas")
        print("N - Salir de aplicacion")
        print("===================================")
        input_value = input().lower()        
        if input_value == "s":
            print("Seleccionaste vender una entrada.")
            manager.get_price()
            manager.apply_discount()
            manager.show_price_with_discount()
            print("===================================")
            answer = input("Quieres completar la venta? (s/n)").lower()
            if answer == "s":
                manager.complete_sell()
                manager.reset_state()
            continue
        if input_value == "m":
            manager.show_prices()
            continue
        if input_value == "r":
            manager.show_sales_report()
            continue
        if input_value == "n":
            print("===================================")
            print("Saliendo de la aplicacion...       ")
            print("===================================")
            sys.exit(0)
        else:
            print("else")
            continue
        print("La opcion es invalida. Intentalo de nuevo.")
main()

