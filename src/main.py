from textnode import TextNode, TextType

def main():
	test = TextNode("Anchor Text", TextType.PLAIN, "https://www.google.com")
	print(test)
main()
