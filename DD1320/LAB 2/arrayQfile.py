from array import array

class ArrayQ:
    def __init__(self):
        self.__data = array('i', [])  #Skapar array av int

    def enqueue(self, value):
        self.__data.append(value) #Lägger till värde i slutet av arrayen

    def dequeue(self):

        return self.__data.pop(0) #Tar bort och returnerar värdet i början av arrayen

    def isEmpty(self):
        return len(self.__data) == 0 # Returnerar True om arrayen är tom, annars False

    def __str__(self):
        return str(list(self.__data)) # Skriver ut arrayen som en lista

