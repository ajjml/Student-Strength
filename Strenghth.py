import pandas as pd
import matplotlib.pyplot as plt

class school:   
    def display(self):
        print("-----Student Details-----")
        print("\nStudent Name :",self.n1)
        print("\nStudent Class :",self.c1)

    def Entry(self):
        self.n1=input("Enter Your Name : ")

        print("1.Biology\n2.Computer Science\n3.Commerse\n4.Humanities")
        choice = int(input("choose your stream :"))
        if choice ==1:
            self.c1="Biology"
        elif choice ==2:
            self.c1 ="Computer Science"
        elif choice ==3:
            self.c1 ="Commerse"
        elif choice == 4:
            self.c1 = "Humanities"
        else:
            print("Enter your stream")
        

    def store(self):
        b=pd.DataFrame([[self.n1,self.c1]],columns=['Name','Stream'])
        b.to_csv('new1.csv',index=False,mode="a",header=False)

    def graph(self):
        s=pd.read_csv('new1.csv')
        l=s["Stream"].value_counts()
        plt.pie(l,labels=l.index,autopct="%1.1f%%")
        plt.title('Student Strength Graph')
        plt.show()






obj=school()
obj.Entry()
obj.display()
obj.store()
obj.graph()

