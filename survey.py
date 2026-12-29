
# Step 1: Preloaded Feedbacks

feedback_data = {
    'S_No': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    'Name': ['Ravi', 'Meera', 'Sam', 'Anu', 'Raj',
             'Divya', 'Arjun', 'Kiran', 'Leela', 'Nisha'],
    'Feedback': [
        '   Very GOOD Service!!!',
        'poor support,        not happy   ',
        'GREAT experience! will come again.',
        'okay     okay...',
        '   not    BAD',
        'Excellent care, excellent staff!',
        'good food and good ambience!',
        'Poor response and poor handling of issue',
        'Satisfied. But could be better.',
        'Good support... quick service.'
    ],
    'Rating': [5, 2, 5, 3, 2, 5, 4, 1, 3, 4]
}


# Step 2: Add More Feedbacks

print("\n" + "=" * 80)
print("                    ADD NEW FEEDBACKS")
print("=" * 80)

n = int(input("How many more feedbacks do you want to add? "))

for i in range(n):

    print(f"\nEntering Feedback {i + 1}")

    name = input("Enter customer name: ")
    feedback = input("Enter written feedback: ")
    rating = int(input("Enter rating (1-5): "))

    while rating < 1 or rating > 5:
        print("Invalid rating. Please enter between 1 and 5.")
        rating = int(input("Enter rating (1-5): "))

    s_no = len(feedback_data['S_No']) + 1

    feedback_data['S_No'].append(s_no)
    feedback_data['Name'].append(name)
    feedback_data['Feedback'].append(feedback)
    feedback_data['Rating'].append(rating)

print("\nNew feedbacks added successfully!")


# Step 3: Text Cleaning

punctuation = ".,!?"

for i in range(len(feedback_data['Feedback'])):

    text = feedback_data['Feedback'][i]

    for p in punctuation:
        text = text.replace(p, "")

    text = ' '.join(text.split())
    text = text.lower()

    feedback_data['Feedback'][i] = text


print("\n" + "=" * 80)
print("                    CLEANED FEEDBACK DATA")
print("=" * 80)

print(f"{'S.No':<8}{'Name':<15}{'Rating':<10}Feedback")
print("-" * 80)

for i in range(len(feedback_data['S_No'])):

    print(f"{feedback_data['S_No'][i]:<8}"
          f"{feedback_data['Name'][i]:<15}"
          f"{feedback_data['Rating'][i]:<10}"
          f"{feedback_data['Feedback'][i]}")

print("=" * 80)


# Step 4: Word Count Insights

def count_word_in_feedbacks(word):

    count = 0

    for feedback in feedback_data['Feedback']:

        if word.lower() in feedback.split():
            count += 1

    return count


print("\n" + "=" * 50)
print("                  WORD COUNT INSIGHTS")
print("=" * 50)

print(f"{'Word':<20}{'Number of Feedbacks'}")
print("-" * 50)

print(f"{'Good':<20}{count_word_in_feedbacks('good')}")
print(f"{'Poor':<20}{count_word_in_feedbacks('poor')}")
print(f"{'Excellent':<20}{count_word_in_feedbacks('excellent')}")

print("=" * 50)


# Step 5: Final Summary and Insights

print("\n" + "=" * 80)
print("                  FINAL SURVEY SUMMARY")
print("=" * 80)

total_rating = sum(feedback_data['Rating'])

total_feedbacks = len(feedback_data['Rating'])

average_rating = total_rating / total_feedbacks

print(f"Total Feedbacks       : {total_feedbacks}")
print(f"Total Rating          : {total_rating}")
print(f"Average Rating        : {average_rating:.2f} / 5")


max_words = 0

for i in range(len(feedback_data['Feedback'])):

    word_count = len(feedback_data['Feedback'][i].split())

    if word_count > max_words:

        max_words = word_count
        longest_feedback = feedback_data['Feedback'][i]
        customer_name = feedback_data['Name'][i]


print("\n" + "-" * 80)
print("                  LONGEST FEEDBACK")
print("-" * 80)

print(f"Customer Name : {customer_name}")
print(f"Feedback      : {longest_feedback}")
print(f"Word Count    : {max_words}")


unique_words = set()

for feedback in feedback_data['Feedback']:

    words = feedback.split()
    unique_words.update(words)


print("\n" + "-" * 80)
print("                    UNIQUE WORDS")
print("-" * 80)

print(", ".join(sorted(unique_words)))

print(f"\nTotal Unique Words: {len(unique_words)}")


# Optional: Sort Feedbacks by Rating

sorted_feedbacks = sorted(
    zip(
        feedback_data['Rating'],
        feedback_data['Name'],
        feedback_data['Feedback']
    ),
    reverse=True
)

print("\n" + "=" * 80)
print("                FEEDBACKS SORTED BY RATING")
print("=" * 80)

print(f"{'Rating':<10}{'Name':<15}Feedback")
print("-" * 80)

for rating, name, feedback in sorted_feedbacks:

    print(f"{rating:<10}{name:<15}{feedback}")

print("=" * 80)

print("\n             SURVEY ANALYSIS COMPLETED")
print("=" * 80)
