# Survey Feedback Analyzer

## Project Overview
The Survey Feedback Analyzer is a Python-based project developed to collect, clean, process and analyse customer survey feedback. It uses fundamental Python concepts such as dictionaries, lists, loops, conditional statements, string manipulation and user-defined functions.

## Objectives
- Store customer feedback using a dictionary of lists.
- Collect additional feedback from users.
- Clean textual feedback by removing punctuation and unnecessary spaces.
- Convert feedback into lowercase.
- Analyse frequently used words.
- Calculate the average customer rating.
- Identify the longest customer feedback.
- Extract unique words from all feedback entries.
- Sort feedback based on ratings.

## Dataset Description
The dataset contains the following attributes:

- **S_No:** Unique serial number of each feedback.
- **Name:** Customer name.
- **Feedback:** Written customer feedback.
- **Rating:** Customer rating between 1 and 5.

The project starts with 10 preloaded feedback entries and allows users to add more.

## Data Cleaning Performed
The following cleaning operations were performed:

1. Removed punctuation marks such as periods, commas, exclamation marks and question marks.
2. Removed unnecessary leading and trailing spaces.
3. Replaced multiple spaces with a single space.
4. Converted all feedback text into lowercase.

## Analysis Performed

### 1. Word Count Insights
Created a user-defined function to count the number of feedback entries containing specific words.

The analysis focuses on:
- Good
- Poor
- Excellent

### 2. Average Rating
Calculated the average customer rating using the total rating divided by the total number of feedback entries.

### 3. Longest Feedback
Identified the customer feedback containing the highest number of words.

### 4. Unique Word Extraction
Extracted all unique words from the feedback dataset using Python sets, eliminating duplicate words.

### 5. Rating-Based Sorting
Sorted customer feedback entries from highest to lowest rating using `zip()` and `sorted()`.

## Python Concepts Used
- Dictionaries
- Lists
- For Loops
- While Loops
- Conditional Statements
- User-Defined Functions
- String Manipulation
- Sets
- List Methods
- Sorting
- Data Processing

## Tools Used
- Python
- Visual Studio Code

## Conclusion
The Survey Feedback Analyzer successfully processes customer feedback and generates meaningful insights from textual survey data. The project demonstrates the practical application of Python fundamentals in data cleaning, data processing and basic data analysis.

It provides an organised approach to understanding customer opinions through ratings, word counts, unique words and feedback summaries.
