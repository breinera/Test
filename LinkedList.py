class node:
    def __init__(self, value: str, no: "node", yes: "node"):
        self.value = value
        self.no = no
        self.yes = yes

headNode = node("Is it bedtime?", None, None)

headNode.no = node("Party", None, None)

headNode.yes = node("Is it the weekend?", None, None)
headNode.yes.no = node("Go to bed", None, None)
headNode.yes.yes = node("Party", None, None)    


tmpNode = headNode
while tmpNode is not None:
    print(tmpNode.value)
    if (tmpNode.yes is not None and tmpNode.no is not None):
        ans = input("Answer yes or no: ")
        if ans == "yes":
            tmpNode = tmpNode.yes
        else:
            tmpNode = tmpNode.no
    else:
        tmpNode = None

print("bye")