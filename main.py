
amnt = int(input("how many students do you have???"))


for i in range(amnt):
    math = int(input('what grade do you have for math?'))
    science = int(input('what grade do you have for science?'))
    english  = int(input('what grade do you have for english?'))
    french = int(input('what grade do you have for French?'))
    physics = int(input('what grade do you have for physics?'))
    print("Next student _____________________________")

marks = {'math': math, 'science': science, 'english': english, 'french': french, 'physics': physics}

question = input('to check average mark press 1 \n to check the highest mark, press 2.')

if question == "1":
    avgnum = math + science + english + french + physics
    avg = avgnum / 5
    print(avg)

elif question == '2':
    anw = max(marks.values())
    print(anw)
    
    

    
 
    