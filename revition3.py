from tkinter import *

root=Tk()
root.geometry("600x600")
root.title("Simple card game")

class Card():
    def __init__(self,master,value):
        self.__value=value
        self.btn=Button(root,text="Click me",command=self.reveal)       
        self.btn.pack(pady=10)
    def get_value(self):
        return self.__value
    def reveal(self):
        self.btn.config(text=self.__value)
class NumberCard(Card):
    def reveal(self):
        self.btn.config(text=self.get_value(),bg="lightblue")
class SymbolCard(Card):
    def reveal(self):
        self.btn.config(text=self.get_value(),bg="lightgreen")
obj1=NumberCard(root,"9")
obj2=SymbolCard(root,"★")
obj3=NumberCard(root,"21")

root.mainloop()