# ==============================
# Import required libraries
# ==============================

import requests                     # For sending HTTP requests
from bs4 import BeautifulSoup       # For parsing HTML content
from nltk.tokenize import RegexpTokenizer  # For tokenizing text using regex
from nltk.corpus import stopwords   # For removing common English stopwords
from collections import Counter     # For counting word frequencies
import nltk                         # Natural Language Toolkit

# ==============================
# Download NLTK stopwords (run once)
# ==============================

nltk.download('stopwords')

# ==============================
# 1. Request the HTML file
# ==============================

url = "https://s3.amazonaws.com/assets.datacamp.com/production/project_147/datasets/2701-h.htm"
r = requests.get(url)               # Send GET request to the URL
r.encoding = 'utf-8'                # Set encoding to UTF-8
html = r.text                       # Extract HTML content as text

# ==============================
# 2. Create BeautifulSoup object
# ==============================

html_soup = BeautifulSoup(html, "html.parser")

# ==============================
# 3. Extract text from HTML
# ==============================

moby_text = html_soup.get_text()

# ==============================
# 4. Tokenize the text using regex
# ==============================

tokenizer = RegexpTokenizer(r'\w+') # Tokenizer that keeps only words
tokens = tokenizer.tokenize(moby_text)

# ==============================
# 5. Convert all tokens to lowercase
# ==============================

words = [word.lower() for word in tokens]

# ==============================
# 6. Remove English stopwords
# ==============================

stop_words = stopwords.words('english')
words_no_stop = [
    word for word in words
    if word not in stop_words
]

# ==============================
# 7. Count word frequencies
# ==============================

count = Counter(words_no_stop)

# ==============================
# 8. Get the 10 most common words
# ==============================

top_ten = count.most_common(10)

# ==============================
# Print the result
# ==============================

print(top_ten)

## Results Interpretation

The most frequent words in *Moby Dick* reveal the main themes and focus of the novel.

Words such as **"whale"**, **"sea"**, **"ship"**, and **"captain"** appear repeatedly, indicating that the story strongly revolves around maritime life and the obsessive pursuit of the whale.

The frequent appearance of **"ahab"** highlights the central role of Captain Ahab and emphasizes his dominance in the narrative.  
This supports the idea that the novel is not only an adventure story but also a deep psychological exploration of obsession and revenge.

## Analytical Insight

By removing stopwords and analyzing word frequencies, we can focus on meaningful terms that carry thematic significance.  
This approach helps identify key motifs without manually reading the entire text.

For example, the dominance of words related to the sea and the whale reflects the novel’s intense focus on nature, fate, and human struggle.  
Such text analysis techniques are useful in literary studies, content analysis, and large-scale document processing.

## Conclusion

This project demonstrates how Python can be used to:
- Collect data from the web
- Clean and preprocess raw text
- Perform basic natural language processing
- Extract meaningful insights from large documents

The same workflow can be applied to news articles, customer reviews, social media data, and other real-world text datasets.  
This makes it a strong foundation for further work in data analysis, NLP, and machine learning.

## One-Line Summary

This analysis shows how simple NLP techniques can uncover thematic patterns in classic literature using Python.
