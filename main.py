import re

with open("the-verdict.txt", encoding="utf-8") as f:
    raw_text = f.read()

# print("Total Number of Characters:", len(raw_text))
# print(raw_text[:99])

# text="Hello, World, This \is a test?"
# result=re.split(r'([,.:;?/\\"()]\s)',text)

# print(result)

# text="Hello, World, This.is a test?"
# result=re.split(r'([,.:;?\"()]\s)',text)
# result=[item.strip() for item in result if item.strip()]

# print(result)


preprocessed = re.split(r'([,.:;?"()]\s*)', raw_text)
preprocessed = [item.strip() for item in preprocessed if item.strip()]

all_words=sorted(set(preprocessed))
vocab_size=len(all_words)
vocab={token:integer for integer,token in enumerate(all_words)}

class simpletokenizer:
    def _init_(self,vocab):
        self.__str__to_int=vocab
        self.__init_to__str={i:s for s,i in vocab.items()}
    def encode(self,text):
        preprocessed=re.split(r'([,.:;?"()]\s*)',text)
        preprocessed=[
            item.strip() for item in preprocessed if item.strip()
        ]
        ids=[self.__str__to_int[s] for s in preprocessed]   
        return ids 



print(vocab_size)
print(vocab)