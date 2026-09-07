class Node:
    def __init__(self,value, next_node = None): #Node som innehåller ett värde och en referens till nästa nod
        self.value = value
        self.next_node = next_node


class LinkedQ:
    def __init__(self):
        self.__first = None #Privata attribut som refererar till den första noden i kön
        self.__last = None 

    def enqueue(self,value):
        new_node = Node(value) #Skapar en ny nod med det givna värdet

        if self.isEmpty(): #Ifall listan är tom
            self.__first = new_node #Sätter den första och sista noden till den nya noden
            self.__last = new_node 

        else:
            self.__last.next_node = new_node #Lägger till den nya noden i slutet av kön
            self.__last = new_node 

    def dequeue(self):
        if self.isEmpty():
            raise IndexError("Kön är tom") #Kan inte ta bort något om kön är tom

        node = self.__first #sparar den första noden i en variabel
        self.__first = self.__first.next_node #Uppdaterar den första noden till nästa nod

        return node.value # Returnerar värdet i den borttagna noden
    

    def isEmpty(self):
        return self.__first is None # Returnerar True om kön är tom, annars False

    def __str__(self):
        values = []
        current_node = self.__first 
        while current_node is not None:
            values.append(current_node.value) #Lägger till värdet i den nuvarande noden i listan
            current_node = current_node.next_node
        return str(values) # Skriver ut listan med värden i kön

