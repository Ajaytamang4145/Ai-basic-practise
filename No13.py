#Demonstration of Basic NLP Tasks Using NLTK in Python

import nltk
print(nltk.__version__)
import re
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer
from nltk import pos_tag

# Download only the parts we actually need
nltk.download('stopwords')
nltk.download('averaged_perceptron_tagger')

# Sample input text
text = "Hello! My name is Alice. I am studying Natural Language Processing using Python. NLP is fun and useful."

# 1. Sentence Tokenization using regex
def simple_sent_tokenize(text):
    return re.split(r'(?<=[.!?])\s+', text.strip())
#  2. Word Tokenization using regex
def simple_word_tokenize(text):
    return re.findall(r'\b\w+\b', text)

# 1. Sentence Tokenization
sentences = simple_sent_tokenize(text)

print("Sentence Tokenization:")
print(sentences)
print()

# 2. Word Tokenization
words = simple_word_tokenize(text)
print("Word Tokenization:")
print(words)
print()

# 3. Stopword Removal
stop_words = set(stopwords.words('english'))
filtered_words = [word for word in words if word.lower() not in stop_words]
print("After Stopword Removal:")
print(filtered_words)
print()

# 4. Word Stemming
stemmer = PorterStemmer()
stemmed_words = [stemmer.stem(word) for word in filtered_words]
print("Stemmed Words:")
print(stemmed_words)
print()

# 5. POS Tagging
pos_tags = pos_tag(filtered_words)
print("Part of Speech Tagging:")
print(pos_tags)

print("Lab no.23, Name: Ajay Tamang, Roll no: 94")

