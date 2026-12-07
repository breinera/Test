class node:
	def __init__(self, value: str, yes: "node", no: "node"):
		self.value = value
		self.yes = yes
		self.no = no


yesNode = node("Go to bed", None, None)
noNode = node("Party", None, None)

headNode = node("Is it bedtime?", yesNode, noNode)

