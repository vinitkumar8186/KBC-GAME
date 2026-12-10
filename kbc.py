questions = [
             ["which is the most basic programming language?","c","python","php","javascript","none",2],
             ["which is the most used programming language?","c","python","php","javascript","none",4],
             ["which programming language was used to make fb?","c","python","php","javascript","none",3],
             ["largest state in India?","Bihar","Rajasthan","Goa","Himachal",2],
             ["smallest state in area?","Goa","Uttrakhand","Kerela","Gujrat","none",1],
             ["where is Taj Mahal?","Gurgaon","Hyderabad","Kolkata","Agra","none",4],
             ["where is Qutub Minar?","Banglore","Goa","New Delhi","Gurgaon","none",3],
             ["what's my height?","5ft","6ft","7ft","4ft","none",2],
             ["which programming language we are using?","python","c","java","php","none",1],
             ["which programming language we are lerning in college?","php","python","javascript","C","none",4],
             ["where do i live?","Hyderabad","Jaipur","Gurgaon","Dharamshala","none",3]
             ]
levels = [1000 , 2000 , 3000 , 5000 , 10000 , 20000 , 40000 ,80000 , 160000 , 320000,640000]
money = 0
for i in range(0 , len(questions)):
    question = questions[i]
   
    print(f"questions for Rs. {levels[i]}")
    print(question[0]) 
    print(f" a.{question[1]}        b.{question[2]}")
    print(f" c.{question[3]}        d.{question[4]}")
    reply = int(input("enter your answer:"))
    if (reply == question[-1]):
        print(f"correct answer,u have won Rs {levels[i]} ")
        if (i==4):
            money = 10000
        elif (i==8):
            money = 230000
        elif(i==10):
            money = 640000
    else:
        print("wrong answer")
        break

print(f"money u can take to home is {money}")
