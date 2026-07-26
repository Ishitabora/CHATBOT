# from transformers import pipeline

# qa = pipeline("question-answering")

# context = "Transformers are used in modern NLP."

# question = "What is used in modern NLP?"

# print(qa(question=question, context=context))


from transformers import pipeline

# question_answerer= pipeline('question-answering')

# context = "I am Abhinav Pathak. I am a student of Computer Science and Engineering at the University of Bennt University. I am in my final year of graduation and I am passionate about Natural Language Processing and Machine Learning. I have worked on several projects in these fields and I am always eager to learn more."

# question = "how much do I earn ?"

# result = question_answerer(
#     question=question,
#     context=context
# )

# print(result)


# ---------------------------- NAMED ENTITY RECOGNITION ----------------------------------

ner = pipeline('ner')

text = 'Lamborghini is a luxury car seen in the streets of New York City.'
print(ner(text))