skills_needed = {'Python', 'SQL', 'Git', 'Docker'}

candidates = [{'Python', 'SQL', 'Git', 'Docker', 'Kubernetes'},
              {'Python', 'SQL', 'JavaScript'},
              {'Python', 'SQL', 'Git', 'HTML/CSS'}]

#Проверка всех нужных навыков
for i in range(len(candidates)):
    if skills_needed.issubset(candidates[i]):
        print(f"{i+1} кандидат имеет все нужные навыки")
    else:
        print(f"{i+1} кандидат не проходит по навыкам!")

#Проверка разницы навыков
for i in range(len(candidates)):
    print(f"У {i+1} кандидата {candidates[i].difference(skills_needed)}")

#Проверка доп. навыков
for i in range(len(candidates)):
    response = skills_needed.difference(candidates[i])
    if len(response) == 0:
        print(f"У {i+1} кандидата нет дополнительных навыков")
        continue
    print(f"У {i+1} кандидата доп. навыки: {response}")