'''class sum:
    def __init__(self,x=0,y=0):
        self.x=x
        self.y=y

    def __str__(self):
        return "({0},{1})".format(self.x,self.y)
    
    def __add__(self,other):
        x=self.x+other.x
        y=self.y+other.y
        return sum(x,y)
    
obj1=sum(1,2)
obj2=sum(4,5)
print(obj1+obj2)'''


'''class A:
    def __init__(self,a):
        self.a=a

    def __lt__(self,other):
        if(self.a<other.a):
            print('the object 1 is less than the object 2')
        else:
            print('the object 2 is less than the object 1')

    def __eq__(self,other):
        if(self.a==other.a):
            print('both object 1 and object 2 are equal')
        else:
            print('not equal')

obj1=A(1)
obj2=A(5)
print('passed value : ',obj1.a,obj2.a)
print(obj1<obj2)
print(obj1==obj2)'''

import random
class fruits:
    def __init__(self):
        self.fruit={'apple':'red',
                    'orange':'orange',
                    'watermelon':'green',
                    'banana':'yellow'


        }

    def quiz(self):
        while(True):
            fruit , color=random.choice(list(self.fruit.items()))
            print(f'what is the color of {fruit}')
            user_answer=input()

            if (user_answer.lower()==color):
                print('correct answer ')
            
            else:
                print('wrong answer')

            option=int(input('if you want to play press 0 or if you want to quit press 1'))

            if(option):
                break

print('welcome to fruit quiz')
fq=fruits()
fq.quiz()
        



    
        

        
    