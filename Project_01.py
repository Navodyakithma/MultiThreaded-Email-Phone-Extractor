#First need to import Some packages
#First import regular Expression package
import re
#Secondly import thread package
from threading import Thread


#In here im going to create custom thread class instead of using build in one
#And this is the Thread number 1 in this project
class thr_01(Thread):
    my_obj = ""
    def __init__(self):
        super().__init__()


    @staticmethod
    def get_email(fun):
        def inside(self,file):
            return fun(self,file)

        return inside

    @get_email
    def function(self,file):
        self.file = file
        return self.start

    def run(self):
        myValue = Get.get_values(self.file,'@')
        print(myValue)


#And this is the Thread Number 2 in this project
class thr_02(Thread):

    def __init__(self):
        super().__init__()

    @staticmethod
    def get_numbers(fun):
        def inside(self, file):
            return fun(self, file)

        return inside

    @get_numbers
    def function(self, file):
        self.file = file
        return self.start

    def run(self):
        myValue = Get.get_values(self.file,0)
        print(myValue)


class Get:
    @staticmethod
    def get_values(file,value):
        if type(value) == int:
            # In this method used for get the Emails of giving file

            # First need to open file 800-555-6789
            with open(file, 'r') as r:
                value = r.read()
                myValue = re.findall("\d*\-{1,2}\d*\-{1,2}\d+", value)
                return myValue

        else:
            # In this method used for get the Emails of giving file

            # First need to open file
            with open(file, 'r') as r:
                value = r.read()
                myValue = re.findall("\w*\.{0,2}\w*\@\w+\.\w+", value)
                return myValue

class Main:
    myObject = thr_01()
    get_email = myObject.function("Path-of-the-file")
    myObject_01 = thr_02()
    get_numbers = myObject_01.function("Path-of-the-file")
    get_email()
    get_numbers()








