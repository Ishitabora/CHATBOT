from transformers import AutoTokenizer

tokenizer = AutoTokenizer.from_pretrained("bert-base-uncased")

def tokenize_first_document(all_documents):

    text = all_documents[0]["content"]

    tokens = tokenizer(text,
                       truncation = True,
                       max_length = 512)

    input_ids = tokens["input_ids"]

    token_words = tokenizer.convert_ids_to_tokens(input_ids)

    print(f"token_words: {token_words}")
    print(f"input_ids: {input_ids}")
    print(f"number of tokens: {len(input_ids)}")

    return tokens