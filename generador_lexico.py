
def lexico (cadena):
     palabras = cadena.split()

     for palabra in palabras:
         if palabra.isdigit():
             print (f"{palabra} - int")
         else:
            try:
                float(palabra)
                if "." in palabra:
                    print(f"{palabra} - real")
                else:
                    print(f"{palabra} - int")
            except ValueError:
                print(f"{palabra} - str")


entrada = "hola 9 9.8 10 mundo"
lexico(entrada)
