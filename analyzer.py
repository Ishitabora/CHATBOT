from transformers import pipeline

classifier = pipeline("sentiment-analysis")

result = classifier(["I love learning NLP!" ,"you are not good."])

print(result)