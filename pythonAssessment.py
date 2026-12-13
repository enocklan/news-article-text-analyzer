
import re
from collections import Counter


# 1. Count occurrences of a specific word
def count_specific_word(text, word):
    if not word:
        return 0

    count = text.lower().count(word.lower())

    return count


# 2. Identify the most common word
def identify_most_common_word(text):
    words = re.findall(r"\b[a-zA-Z0-9]+\b", text.lower())

    if not words:
        return None

    word_counts = Counter(words)

    most_common = word_counts.most_common(1)

    return most_common[0][0]


# 3. Calculate average word length
def calculate_average_word_length(text):
    words = re.findall(r"\b[a-zA-Z0-9]+\b", text)

    if len(words) == 0:
        return 0

    total_length = 0

    for word in words:
        total_length += len(word)

    average_length = total_length / len(words)

    return float(average_length)


# 4. Count the number of paragraphs
def count_paragraphs(text):
    if not text.strip():
        return 1

    paragraphs = re.split(r"\n\s*\n", text.strip())

    return len([paragraph for paragraph in paragraphs if paragraph.strip()])


# 5. Count the number of sentences
def count_sentences(text):
    if not text.strip():
        return 1

    sentences = re.findall(r"[.!?]+", text)

    return len(sentences)


# Main program
def main():

    print("===================================")
    print("       NEWS ARTICLE ANALYZER")
    print("===================================")

    print("\nEnter your news article.")
    print("Type END on a new line when finished.")

    article_lines = []

    # Use a while loop to collect article text
    while True:
        line = input()

        if line.strip().upper() == "END":
            break
        else:
            article_lines.append(line)

    article = "\n".join(article_lines)

    if not article.strip():
        print("\nNo article entered.")
        return

    # Menu-based interface
    while True:

        print("\n========== TEXT ANALYSIS MENU ==========")
        print("1. Count a Specific Word")
        print("2. Identify Most Common Word")
        print("3. Calculate Average Word Length")
        print("4. Count Paragraphs")
        print("5. Count Sentences")
        print("6. Display All Analysis Results")
        print("7. Exit")

        choice = input("\nEnter your choice (1-7): ")

        if choice == "1":

            search_word = input("Enter the word to search for: ")

            count = count_specific_word(article, search_word)

            print(f"The word '{search_word}' appears {count} times.")

        elif choice == "2":

            common_word = identify_most_common_word(article)

            print(f"Most common word: {common_word}")

        elif choice == "3":

            average = calculate_average_word_length(article)

            print(f"Average word length: {average:.2f}")

        elif choice == "4":

            paragraphs = count_paragraphs(article)

            print(f"Number of paragraphs: {paragraphs}")

        elif choice == "5":

            sentences = count_sentences(article)

            print(f"Number of sentences: {sentences}")

        elif choice == "6":

            print("\n========== ANALYSIS RESULTS ==========")

            search_word = input("Enter a word to count: ")

            print(
                f"Occurrences of '{search_word}': "
                f"{count_specific_word(article, search_word)}"
            )

            print(
                f"Most common word: "
                f"{identify_most_common_word(article)}"
            )

            print(
                f"Average word length: "
                f"{calculate_average_word_length(article):.2f}"
            )

            print(
                f"Number of paragraphs: "
                f"{count_paragraphs(article)}"
            )

            print(
                f"Number of sentences: "
                f"{count_sentences(article)}"
            )

        elif choice == "7":

            print("Thank you for using News Article Analyzer!")
            break

        else:

            print("Invalid choice. Please select a number between 1 and 7.")


# Execute the main program
if __name__ == "__main__":
    main()
