# Moby Dick Word Frequency Analysis

This project performs a basic **text analysis** on the novel *Moby Dick* by Herman Melville.
The text is collected from an online source, cleaned, tokenized, and analyzed to find the
most frequently occurring words.

This project is based on a **DataCamp Text Mining project** and implemented using Python.

---

## 📌 Project Overview

The goal of this project is to:
- Fetch raw text data from a web source
- Extract and clean the textual content
- Remove common English stopwords
- Count word frequencies
- Identify the top 10 most frequent words in the text

---

## 🛠 Technologies Used

- Python
- requests
- BeautifulSoup
- NLTK
- collections.Counter
- Jupyter Notebook

---

## 📂 Project Structure


---

## ▶ How to Run

### Option 1: Run Python Script
```bash
python moby_wordcount.py

Option 2: Run Jupyter Notebook

1. Launch Jupyter Notebook

2. Open moby_dick_wordcount.ipynb

3. Run all cells from top to bottom

[('whale', 906), ('one', 889), ('like', 647), ('man', 605), ...]

📚 Data Source

Moby Dick text provided by DataCamp

Original text from Project Gutenberg

💡 What I Learned

How to scrape and parse HTML content using BeautifulSoup

Basic text preprocessing techniques (tokenization, lowercasing, stopword removal)

Using Counter to analyze word frequency

Structuring a small data analysis project for GitHub

🚀 Future Improvements

Visualize word frequencies using matplotlib or seaborn

Generate a word cloud

Compare word frequencies across different chapters

Apply TF-IDF or topic modeling techniques

👤 Author

Created by [Lee HyunJun]