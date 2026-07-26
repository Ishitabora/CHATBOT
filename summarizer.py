# from transformers import pipeline

# summarizer = pipeline("summarization")

# text = """
# Artificial Intelligence (AI) has rapidly evolved from a niche area of academic research into one of the most influential technologies of the 21st century. Over the last decade, advances in computing power, the availability of massive datasets, and breakthroughs in machine learning algorithms have enabled AI systems to perform tasks that were once considered uniquely human. Today, AI is used in industries ranging from healthcare and finance to transportation, education, and entertainment.

# One of the most significant applications of AI is in healthcare. Machine learning models can analyze medical images such as X-rays, MRIs, and CT scans with remarkable accuracy. These systems assist doctors in detecting diseases like cancer at earlier stages, often improving patient outcomes. AI is also being used to accelerate drug discovery by identifying promising compounds and predicting their effectiveness before expensive laboratory testing begins. Additionally, personalized treatment plans can be developed using patient data, allowing healthcare providers to tailor therapies to individual needs."""

# print(summarizer(text))



from transformers import pipeline

summarizer = pipeline("summarization",
                      model="t5-small")

text1 = summarizer(
    """
    Artificial Intelligence (AI) is transforming industries across the world. In healthcare, AI systems help doctors detect diseases earlier and recommend treatments more accurately. In transportation, self-driving cars use AI to understand their surroundings and make driving decisions in real time. Businesses use AI-powered chatbots to improve customer support and automate repetitive tasks. However, AI also raises concerns about job displacement, privacy, and ethical decision-making. As AI technology continues to evolve, governments and organizations are working to create regulations that ensure AI is used responsibly and benefits society as a whole.
"""
)
summary_text = text1[0]['summary_text']

result1 = summarizer(
    summary_text,
    max_length=40,
    min_length=15,
    do_sample=False
)

print(result1)