# Packages 
import matplotlib.pyplot as plt
import matplotlib.image as img
import random
import time

# Variables
hiragana = []

box_1 = []
box_2 = []
box_3 = []
box_4 = []
box_5 = []
box_6 = []
box_7 = []
archive = []

quiz_1 = []
quiz_2 = []
quiz_3 = []
quiz_4 = []
quiz_5 = []
quiz_6 = []
quiz_7 = []
quiz_archive = []

# Save function
def save():
    save_string = ''
    for item in hiragana:
        
        item_count = 0
        hiragana_count = 0
        
        for info in item:
                
            if type(info) == tuple:
                
                if len(info) == 1:
                    save_string += str(info[0])
                else:
                    save_string += '('
                    save_string += str(info[0])
                    save_string += ','
                    save_string += str(info[1])
                    save_string += ')'
                    
            else:
                save_string += str(info)
                
            if item_count != 3:
                save_string += ','
                
            item_count += 1
        
        if hiragana_count != 45: 
            save_string += '\n'
            
        hiragana_count += 1
        
    file = open(r'progress.txt', 'w')
    file.write(save_string)
    file.close()

# Open file and read in progress
print('Reading in data...')

with open(r'progress.txt') as file:
    content = file.readlines()
    
for i in content:
    row = i.strip()
    
    if '(' not in row:
        row = row.split(',')
        tuple_content = [row[1]]
        row[1] = tuple(tuple_content)
        row[2] = int(row[2])
        row[3] = int(row[3])
        
    else:
        row = row.replace(',(', ';').replace('),', ';').split(';')
        tuple_content = row[1].split(',')
        row[1] = (tuple_content[0], tuple_content[1])
        temp = row[2]
        del row[2]
        for num in temp.split(','):
            row.append(int(num))
    
    hiragana += [row]
    
for i in hiragana:
    if i[2] == 8:
        archive.append(i)
    elif i[2] == 7:
        box_7.append(i)
    elif i[2] == 6:
        box_6.append(i)
    elif i[2] == 5:
        box_5.append(i)
    elif i[2] == 4:
        box_4.append(i)
    elif i[2] == 3:
        box_3.append(i)
    elif i[2] == 2:
        box_2.append(i)
    else:
        box_1.append(i)
        
print('Load complete!')

# Begin the code, quizzing from the highest number box
progress = False
while progress == False:
    decision = input('Hey you! Ready to learn hiragana? (Type "check" to check progress) ')

    if decision in ('y', 'ye', 'yes', 'Y', 'Ye', 'Yes'):
        progress = True
        running = True
        
    elif decision == 'check':
        
        box_count = {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0, '6': 0, '7': 0, 'Archive': 0}
        box_loc = [x[2] for x in hiragana]

        for i in box_loc:
            if str(i) in box_count.keys():
                box_count[str(i)] += 1
            else:
                box_count['Archive'] += 1
                
        for i in box_count.keys():
            print(f'Box {i}: {box_count[i]}')
        
        progress = False
        running = False
        
    else:
        running = False
    
# Beginning of while loop here
while running:
    
    # If progress is made (or you somehow got every question wrong enough times lol)
    if len(box_1) != 46:
        print("\nIt's nice to have you back!")
        print('----------------------------------------------------------------------------')
        print("\nWe're going to start with the hiragana you've gotten right most, but all of them might not appear!")
        print('Feel free to type "check" at any moment to check your progress!')
        time.sleep(2)
        
    # Else first-time introduction
    else:
        print('\nGreat! Since this is your first time, lemme walk you through how this works!')
        print('----------------------------------------------------------------------------')
        print("I'm going to show you one hiragana, and you're going to type in what hiragana this is! Simple as that!")
        print("Close the hiragana I show you when you're ready to answer!\n")
        print("Just a heads up, your progress only saves when you finish everything, so be careful!\n")
        print('''Remember that you're able to type "check" at any given time to check your progress!''')
        time.sleep(6)
        
    # Check each box and create a list of items to quiz on from each box (The higher the box the lower the chances of quizzing)
    inclusion = (True, False)
    quiz_num = 1
    
    # If box 7 is not empty
    if len(box_7) != 0:
        for i in box_7:
            quiz = random.choices(inclusion, weights = [1, 6])[0]
            if quiz:
                quiz_7.append(i)
                
        if len(quiz_7) != 0:
            print('\n----------------------------------------------------------------------------')
            print(f'Time for box 7! There are {box_count["7"]} hiragana here')
            time.sleep(1)
            random.shuffle(quiz_7)
            for i in quiz_7:
                quizzing = True
                while quizzing:
                    image = img.imread(i[0])
                    plt.imshow(image)
                    plt.axis('off')
                    plt.show()
                    answer = input(f'Question {quiz_num}: What hiragana is this? (Make sure you close the hiragana to answer!) ')
                    if answer in i[1]:
                        print('Correct! You go! Onto the next question <3\n')
                        i[2] += 1
                        quiz_num += 1
                        quizzing = False
                    elif answer == 'check' or answer == 'Check':
                        print(f"You're on question {quiz_num} out of {len(quiz_7)} questions in this box")
                    else:
                        if len(i[1]) == 1:
                            print(f'Sorry, the correct answer was "{i[1][0]}" :(\n')
                        else:
                            print(f'Sorry, the correct answer was either "{i[1][0]}" or "{i[1][1]}" :(\n')
                        quiz_num += 1
                        i[2] -= 1
                        i[3] += 1
                        quizzing = False

            print('Box 7 is done, on to box 6!')
            print("Take a little breather, we'll start in 10 seconds :)")
            
            save()
            
            time.sleep(10)
            
        else:
            print('Nvm, luckily or unluckily, no box 7 for today :)')
            print('Onto box 6 now!')
            time.sleep(2)
                    
    # If box 6 is not empty
    if len(box_6) != 0:
        for i in box_6:
            quiz = random.choices(inclusion, weights = [1, 5])[0]
            if quiz:
                quiz_6.append(i)
                
        if len(quiz_6) != 0:
            print('\n----------------------------------------------------------------------------')
            print(f'Time for box 6! There are {box_count["6"]} hiragana here')
            time.sleep(1)
            random.shuffle(quiz_6)
            for i in quiz_6:
                quizzing = True
                while quizzing:
                    image = img.imread(i[0])
                    plt.imshow(image)
                    plt.axis('off')
                    plt.show()
                    answer = input(f'Question {quiz_num}: What hiragana is this? (Make sure you close the hiragana to answer!) ')
                    if answer in i[1]:
                        print('Correct! You go! Onto the next question <3\n')
                        i[2] += 1
                        quiz_num += 1
                        quizzing = False
                    elif answer == 'check' or answer == 'Check':
                        print(f"You're on question {quiz_num} out of {len(quiz_6)} questions in this box")
                    else:
                        if len(i[1]) == 1:
                            print(f'Sorry, the correct answer was "{i[1][0]}" :(\n')
                        else:
                            print(f'Sorry, the correct answer was either "{i[1][0]}" or "{i[1][1]}" :(\n')
                        quiz_num += 1
                        i[2] -= 1
                        i[3] += 1
                        quizzing = False

            print('Box 6 is done, on to box 5!')
            print("Take a little breather, we'll start in 10 seconds :)")
            
            save()
            
            time.sleep(10)
            
        else:
            print('Nvm, luckily or unluckily, no box 6 for today :)')
            print('Onto box 5 now!')
            time.sleep(2)
                    
    # If box 5 is not empty
    if len(box_5) != 0:
        for i in box_5:
            quiz = random.choices(inclusion, weights = [1, 4])[0]
            if quiz:
                quiz_5.append(i)
                
        if len(quiz_5) != 0:
            print('\n----------------------------------------------------------------------------')
            print(f'Time for box 5! There are {box_count["5"]} hiragana here')
            time.sleep(1)
            random.shuffle(quiz_5)
            for i in quiz_5:
                quizzing = True
                while quizzing:
                    image = img.imread(i[0])
                    plt.imshow(image)
                    plt.axis('off')
                    plt.show()
                    answer = input(f'Question {quiz_num}: What hiragana is this? (Make sure you close the hiragana to answer!) ')
                    if answer in i[1]:
                        print('Correct! You go! Onto the next question <3\n')
                        i[2] += 1
                        quiz_num += 1
                        quizzing = False
                    elif answer == 'check' or answer == 'Check':
                        print(f"You're on question {quiz_num} out of {len(quiz_5)} questions in this box")
                    else:
                        if len(i[1]) == 1:
                            print(f'Sorry, the correct answer was "{i[1][0]}" :(\n')
                        else:
                            print(f'Sorry, the correct answer was either "{i[1][0]}" or "{i[1][1]}" :(\n')
                        quiz_num += 1
                        i[2] -= 1
                        i[3] += 1
                        quizzing = False
                    
            print('Box 5 is done, on to box 4!')
            print("Take a little breather, we'll start in 10 seconds :)")
            
            save()
            
            time.sleep(10)
            
        else:
            print('Nvm, luckily or unluckily, no box 5 for today :)')
            print('Onto box 4 now!')
            time.sleep(2)
                    
    # If box 4 is not empty
    if len(box_4) != 0:
        for i in box_4:
            quiz = random.choices(inclusion, weights = [1, 3])[0]
            if quiz:
                quiz_4.append(i)
                
        if len(quiz_4) != 0:
            print('\n----------------------------------------------------------------------------')
            print(f'Time for box 4! There are {box_count["4"]} hiragana here')
            time.sleep(1)
            random.shuffle(quiz_4)
            for i in quiz_4:
                quizzing = True
                while quizzing:
                    image = img.imread(i[0])
                    plt.imshow(image)
                    plt.axis('off')
                    plt.show()
                    answer = input(f'Question {quiz_num}: What hiragana is this? (Make sure you close the hiragana to answer!) ')
                    if answer in i[1]:
                        print('Correct! You go! Onto the next question <3\n')
                        i[2] += 1
                        quiz_num += 1
                        quizzing = False
                    elif answer == 'check' or answer == 'Check':
                        print(f"You're on question {quiz_num} out of {len(quiz_4)} questions in this box")
                    else:
                        if len(i[1]) == 1:
                            print(f'Sorry, the correct answer was "{i[1][0]}" :(\n')
                        else:
                            print(f'Sorry, the correct answer was either "{i[1][0]}" or "{i[1][1]}" :(\n')
                        quiz_num += 1
                        i[2] -= 1
                        i[3] += 1
                        quizzing = False
                    
            print('Box 4 is done, on to box 3!')
            print("Take a little breather, we'll start in 10 seconds :)")
            time.sleep(10)

            save()
            
        else:
            print('Nvm, luckily or unluckily, no box 4 for today :)')
            print('Onto box 3 now!')
            time.sleep(2)
            
    # If box 3 is not empty
    if len(box_3) != 0:
        for i in box_3:
            quiz = random.choices(inclusion, weights = [1, 2])[0]
            if quiz:
                quiz_3.append(i)
                
        if len(box_3) != 0:
            print('\n----------------------------------------------------------------------------')
            print('Time for box 3!')
            time.sleep(1)
            random.shuffle(box_3)
            for i in box_3:
                quizzing = True
                while quizzing:
                    image = img.imread(i[0])
                    plt.imshow(image)
                    plt.axis('off')
                    plt.show()
                    answer = input(f'Question {quiz_num}: What hiragana is this? (Make sure you close the hiragana to answer!) ')
                    if answer in i[1]:
                        print('Correct! You go! Onto the next question <3\n')
                        i[2] += 1
                        quiz_num += 1
                        quizzing = False
                    elif answer == 'check' or answer == 'Check':
                        print(f"You're on question {quiz_num} out of {len(quiz_3)} questions in this box")
                    else:
                        if len(i[1]) == 1:
                            print(f'Sorry, the correct answer was "{i[1][0]}" :(\n')
                        else:
                            print(f'Sorry, the correct answer was either "{i[1][0]}" or "{i[1][1]}" :(\n')
                        quiz_num += 1
                        i[2] -= 1
                        i[3] += 1
                        quizzing = False
                    
            print('Box 3 is done, on to box 2!')
            print("Take a little breather, we'll start in 10 seconds :)")
            time.sleep(10)

            save()
            
        else:
            print('Nvm, luckily or unluckily, no box 3 for today :)')
            print('Onto box 2 now!')
            time.sleep(2)
            
    # If box 2 is not empty
    if len(box_2) != 0:
        for i in box_2:
            quiz = random.choices(inclusion, weights = [1, 1])[0]
            if quiz:
                quiz_2.append(i)
                
        if len(box_2) != 0:
            print('\n----------------------------------------------------------------------------')
            print('Time for box 2!')
            time.sleep(1)
            random.shuffle(box_2)
            for i in box_2:
                quizzing = True
                while quizzing:
                    image = img.imread(i[0])
                    plt.imshow(image)
                    plt.axis('off')
                    plt.show()
                    answer = input(f'Question {quiz_num}: What hiragana is this? (Make sure you close the hiragana to answer!) ')
                    if answer in i[1]:
                        print('Correct! You go! Onto the next question <3\n')
                        i[2] += 1
                        quiz_num += 1
                        quizzing = False
                    elif answer == 'check' or answer == 'Check':
                        print(f"You're on question {quiz_num} out of {len(quiz_2)} questions in this box")
                    else:
                        if len(i[1]) == 1:
                            print(f'Sorry, the correct answer was "{i[1][0]}" :(\n')
                        else:
                            print(f'Sorry, the correct answer was either "{i[1][0]}" or "{i[1][1]}" :(\n')
                        quiz_num += 1
                        i[2] -= 1
                        i[3] += 1
                        quizzing = False
                    
            print('Box 2 is done, on to box 1!')
            print("Take a little breather, we'll start in 10 seconds :)")
            time.sleep(10)

            save()

        else:
            print('Nvm, luckily or unluckily, no box 2 for today :)')
            print('Onto box 1 now!')
            time.sleep(2)
                
    # If box 1 is not empty
    if len(box_1) != 0:
        print('\n----------------------------------------------------------------------------')
        print('Time for box 1!')
        time.sleep(1)
        random.shuffle(box_1)
        for i in box_1:
            quizzing = True
            while quizzing:
                image = img.imread(i[0])
                plt.imshow(image)
                plt.axis('off')
                plt.show()
                answer = input(f'Question {quiz_num}: What hiragana is this? (Make sure you close the hiragana to answer!) ')
                if answer in i[1]:
                    print('Correct! You go! Onto the next question <3\n')
                    i[2] += 1
                    quiz_num += 1
                    quizzing = False
                elif answer == 'check' or answer == 'Check':
                    print(f"You're on question {quiz_num} out of {len(box_1)} questions in this box")
                else:
                    if len(i[1]) == 1:
                        print(f'Sorry, the correct answer was "{i[1][0]}" :(\n')
                    else:
                        print(f'Sorry, the correct answer was either "{i[1][0]}" or "{i[1][1]}" :(\n')
                    quiz_num += 1
                    i[3] += 1
                    quizzing = False
                
                
    time.sleep(1)
    print("That's all the hiragana practice for today, amazing job, you!")
    print('Take a moment to breathe and give yourself a pat on the back before we go over your stats for today\n')
    time.sleep(6)
    
    # Review messages
    print('Alright stats time!')
    print('\n----------------------------------------------------------------------------')
    
    # Stats time
    total_missed = sum([i[3] for i in hiragana])
    print(f'Looks like you missed a total of {total_missed} questions today')
    if total_missed == 0:
        print("Incredible job! I'm so proud of you <3")
    elif total_missed < 4:
        print("Not bad at all, almost there to perfection! :)")
    elif total_missed < 8: 
        print('Getting there! Maybe tomorrow will be better!')
    else:
        print("Might want to do a bit more studying...\nI'm more than willing to help!")
        
    time.sleep(3)
        
    # Save progress here
    print("With that being said, let's save your progress now!\n")
    time.sleep(1)
    print('**Saving...**')
    
    save()
    
    time.sleep(3)
    
    print('Your progress has been saved, you are all done :)')
    
    time.sleep(1)
    
    print('Good job today, you!')

    time.sleep(1)

    print('I love you so muchhhhhh mwah :*')
    print("Keep up the good work, I'll always be cheering you on <3")
    print('- Kenzo')

    time.sleep(1)
    
    running = False
