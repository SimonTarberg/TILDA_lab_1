from array import array
from arrayQfile import ArrayQ
from linkedQFile import LinkedQ
    


def get_user_input():
    #Läser in kort, delar upp raden och konverterar till en lista med heltal
    rad = input("Skriv korten (1-5) i valfri ordning, separerade med mellanslag: ")
    kort_lista = rad.split()
    return [int(kort) for kort in kort_lista] 

def trolla():
    q = LinkedQ() #skapar en instans av LinkedQ
    kort_lista = get_user_input() 
    for kort in kort_lista:
        q.enqueue(kort) #Lägger till korten i kön
    sorted_list = []
    while not q.isEmpty():
        top_card = q.dequeue()
        q.enqueue(top_card)
        next_card = q.dequeue()
        sorted_list.append(next_card) #Lägger till varan kort i den sorterade listan tills kön är tom

    print("Trolleritricklista:", sorted_list)


if __name__ == "__main__":
    trolla()





