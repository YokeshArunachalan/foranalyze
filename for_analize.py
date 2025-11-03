sentences = ["I Love AI","This is Boring.","I hate waiting for results","A is amazing"]
for sentence in sentences:
    if "Love" in sentence or "amazing" in sentence:
        print(f"Positive : {sentence}")
    elif "hate" in sentence or "Boring" in sentence:
        print(f"Negative : {sentence}")
    else:
        print(f"Neutral : {sentence}")