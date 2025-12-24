# challenge3_online_exam.py

class Category:
    def __init__(self, name):
        self.name = name


class Topic:
    def __init__(self, name):
        self.name = name


class Question:
    def __init__(self, text, category, topic):
        self.text = text
        self.category = category
        self.topic = topic


class MCQQuestion(Question):
    def __init__(self, text, category, topic, options, answer):
        super().__init__(text, category, topic)
        self.options = options
        self.answer = answer


class ParagraphQuestion(Question):
    def __init__(self, text, category, topic):
        super().__init__(text, category, topic)


class OnlineExam:
    def __init__(self):
        self.questions = []

    def add_question(self, question):
        self.questions.append(question)

    def total_questions(self):
        return len(self.questions)

    def questions_by_topic(self, topic_name):
        return [q for q in self.questions if q.topic.name == topic_name]

    def questions_by_topic_and_category(self, topic_name, category_name):
        return [
            q for q in self.questions
            if q.topic.name == topic_name and q.category.name == category_name
        ]


# ---------------- USER INPUT ----------------

if __name__ == "__main__":
    exam = OnlineExam()

    n = int(input("Enter number of questions: "))

    for i in range(n):
        print(f"\nQuestion {i + 1}")

        q_type = input("Type (mcq/paragraph): ").lower()
        text = input("Enter question text: ")
        category_name = input("Enter category: ")
        topic_name = input("Enter topic: ")

        category = Category(category_name)
        topic = Topic(topic_name)

        if q_type == "mcq":
            options = input("Enter options (comma separated): ").split(",")
            answer = input("Enter correct answer: ")
            question = MCQQuestion(text, category, topic, options, answer)
        else:
            question = ParagraphQuestion(text, category, topic)

        exam.add_question(question)

    print("\n--- RESULTS ---")
    print("Total Questions:", exam.total_questions())

    search_topic = input("\nEnter topic to search: ")
    print(
        "Questions by Topic:",
        [q.text for q in exam.questions_by_topic(search_topic)]
    )

    search_category = input("Enter category to search: ")
    print(
        "Questions by Topic & Category:",
        [
            q.text for q in exam.questions_by_topic_and_category(
                search_topic, search_category
            )
        ]
    )
