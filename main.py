import os
import re

# Stop words: Common words that carry no technical meaning for an ATS
STOP_WORDS = {"and", "the", "to", "of", "in", "a", "with", "for", "on", "as", 
              "an", "by", "is", "this", "that", "it", "are", "we", "you", "i"}

def read_file(filepath):
    """
    Reads a text file safely. 
    A good engineer always anticipates that a file might be missing or locked.
    """
    if not os.path.exists(filepath):
        print(f"[ERROR] File missing: '{filepath}'. Did you create it?")
        return ""
    
    try:
        with open(filepath, 'r', encoding='utf-8') as file:
            return file.read()
    except Exception as e:
        print(f"[ERROR] Could not read '{filepath}'. Reason: {e}")
        return ""

def extract_keywords(text):
    """
    Cleans raw text and converts it into a Set of unique keyword tokens.
    """
    if not text:
        return set()

    # 1. Normalize: Convert everything to lowercase
    text = text.lower()
    
    # 2. Sanitize: Use Regex to strip out punctuation. 
    # We only want letters, numbers, and spaces.
    text = re.sub(r'[^a-z0-9\s]', '', text)
    
    # 3. Tokenize: Split the string into a list of words, then cast to a Set 
    # to mathematically eliminate duplicates.
    words = set(text.split())
    
    # 4. Filter: Remove the useless stop words using Set difference (-)
    return words - STOP_WORDS

def calculate_match(resume_words, jd_words):
    """
    Calculates the overlap percentage and identifies missing keywords 
    using mathematical Set operations.
    """
    if not jd_words:
        print("[WARNING] Job description has no valid keywords. Cannot calculate match.")
        return 0.0, set()
        
    # The intersection (&) finds words present in BOTH sets.
    matched_words = resume_words.intersection(jd_words)
    
    # The difference (-) finds words in the JD that are NOT in your resume.
    missing_words = jd_words.difference(resume_words)
    
    # Calculate percentage
    match_percentage = (len(matched_words) / len(jd_words)) * 100
    
    return match_percentage, missing_words

def main():
    print("--- Starting ATS Keyword Matcher ---")
    
    resume_file = "my_resume.txt"
    jd_file = "job_description.txt"

    # Step 1: Read Files
    print("Reading files...")
    resume_text = read_file(resume_file)
    jd_text = read_file(jd_file)

    # Step 2: Extract & Clean Keywords
    if resume_text and jd_text:
        resume_keywords = extract_keywords(resume_text)
        jd_keywords = extract_keywords(jd_text)
        
        # Step 3: Compute Logic
        match_score, missing = calculate_match(resume_keywords, jd_keywords)
        
        # Step 4: Output Results
        print("\n--- RESULTS ---")
        print(f"ATS Match Score: {match_score:.2f}%")
        print(f"Total Missing Keywords: {len(missing)}")
        print("\nKeywords you need to add to your resume:")
        # Sorting them makes it easier to read.
        for word in sorted(missing):
            print(f" - {word}")
    else:
        print("\n[FAILED] Missing text data. Create 'my_resume.txt' and 'job_description.txt' with some dummy text to test.")

if __name__ == "__main__":
    main()