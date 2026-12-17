def read_faq(path):
    with open(path, "r") as file:
        data = file.read()
    sections = data.split("##")
    questions = []
    answers = []
    for section in sections:
        if section.strip():
            lines = section.strip().split("\n")
            questions.append(lines[0].strip())
            answers.append("\n".join(lines[1:]).strip())
    return questions, answers


path = "data/faq.md"
questions, answers = read_faq(path)
print("ALL FAQ HEADINGS")
for question in questions:
    print(question)
while True:
    search = input("\nEnter your question (or bye to exit): ")
    if search.lower() == "bye":
        print("Thank you!")
        break
    found = False
    for i in range(len(questions)):
        if search.lower() in questions[i].lower():
            print(answers[i])
            found = True
            break
    if not found:
        print("Question not found")