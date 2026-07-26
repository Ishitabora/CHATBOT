# from transformers import AutoTokenizer

# tokenizer = AutoTokenizer.from_pretrained("bert-base-uncased")

# tokens = tokenizer.tokenize("NLP is amazing!")

# print(tokens)

from transformers import AutoTokenizer

tokenizer = AutoTokenizer.from_pretrained("bert-base-uncased")

sequence = "Using a Transformer network is simple"

tokens = tokenizer.tokenize(sequence)
print(tokens)

encoded_sequence = tokenizer(sequence)
print(encoded_sequence)

ids = tokenizer.convert_tokens_to_ids(tokens)
print(ids)

decoded_tokens = tokenizer.convert_ids_to_tokens(ids)
print(decoded_tokens) 

decoded_sequence = tokenizer.decode(ids)
print(decoded_sequence)