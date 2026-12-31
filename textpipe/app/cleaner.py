import re

txt = """Python is the most beautiful language that a human being has ever created.
I recommend python for a first programming language"""
ntxt = "This regular expression example was made on December 6,  2019 and revised on July 8, 2021"
sample_text = "I love teaching. If you do not love teaching what else can you love. I love Python if you do not love something which can give you all the capabilities to develop an application what else can you love"


# findall
# matches = re.findall("python", txt, re.I)  # re.I includes both,  lowercase and uppercase letter
# matches = re.findall("python", txt) # only the exact word matching the letter casing

matches = re.findall("python|Python", txt)  # | or ] both work, "Pp]ython"
print(matches)

# replacing substring
rpt = re.sub("python | Python", "anylang ", txt, flags=re.I)
# syntax -> re.sub("string to replace", "newString", main text)
print(rpt)

reg_pattern = r"\d"  # get all the numbers separated
reg_patt = r"\d+"  # get all the numbers as they are

match_reg = re.findall(reg_pattern, ntxt)
match_reg1 = re.findall(reg_patt, ntxt)
print(match_reg)
print(match_reg1)

# print(re.sub(r"\s+", " ", text)) # many spaces become one

words = re.findall(r"\b\w+\b", sample_text.lower())
counts = {}
for word in words:
    counts[word] = counts.get(word, 0) + 1

print(counts)


def clean_text(text):
    if not isinstance(text, str):
        raise TypeError("enter a string")

    text = re.sub(r"\s+", " ", text)
    text = re.sub(r"!{2,}", "!", text)
    text = re.sub(r"\.{2,}", ".", text)
    text = re.sub(r"\?{2,}", "?", text)
    return text.strip()


print(clean_text("temp   is  101.2...   ok!!! really???   yes"))


# test exp


# def dms(txt):
#     arr = {None, 123}
#     if isinstance(txt, str):
#         txt = re.sub("\s+", "", txt)
#         return txt
#     else:
#         raise TypeError("enter a string")


# print(repr(dms(None)))


if __name__ == "__main__":
    print(clean_text("temp   is  101.2...   ok!!! really???   yes"))
