questions = [
    [
        "Which language was used to create fb?" , "Python" ,"French" , 
        "JavaScript","Php" ,"None" , 4
    ],
    [
        "Which company created the iPhone?" , "Google" ,"Apple" , 
        "Nokia","Samsung" ,"None" , 2
    ],
    [
        "Who is the founder of Microsoft?" , "Steve Jobs" ,"Bill Gates" , 
        "Mark Zuckerberg","Elon Musk" ,"None" , 2
    ],
    [
        "What does CPU stand for?" , "Central Process Unit" ,"Computer Personal Unit" , 
        "Central Processing Unit","Central Processor Utility" ,"None" , 3
    ],
    [
        "Which is the largest planet?" , "Earth" ,"Mars" , 
        "Jupiter","Saturn" ,"None" , 3
    ],
    [
        "Which is the smallest prime number?" , "0" ,"1" , 
        "2","3" ,"None" , 3
    ],
    [
        "Who discovered gravity?" , "Newton" ,"Einstein" , 
        "Tesla","Galileo" ,"None" , 1
    ],
    [
        "Which programming language is this quiz written in?" , "Java" ,"C++" , 
        "Python","C" ,"None" , 3
    ],
    [
        "Which ocean is the largest?" , "Indian" ,"Atlantic" , 
        "Pacific","Arctic" ,"None" , 3
    ],
    [
        "Which is the national sport of India?" , "Cricket" ,"Hockey" , 
        "Kabaddi","Football" ,"None" , 2
    ],
]


levels = [1000,2000,3000,5000,10000,20000,40000,80000,160000,320000]
money = 0

for i in range(0, len(questions)):
    question = questions[i]
    print(f"\nQuestion for Rs.{levels[i]}")
    print(f"a.{question[1]}        b.{question[2]}")
    print(f"c.{question[3]}        d.{question[4]}")
    reply = int(input("Enter your answer(1-4) "))
    if(reply == question[-1] ):
         print("Correct answer , you have won Rs.", levels[i])
         if(i == 4):
            money = 10000
         elif(i == 9):
            money = 320000
    else:
         print("Wrong Answer!")
         break

print("\nYour take home Money:", money)