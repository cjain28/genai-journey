from transformers import pipeline
clf = pipeline("sentiment-analysis")
print(clf(["I love this course", "This bug is driving me crazy"]))
print(clf(["The food was great but the service was slow"]))

# pipeline hides three steps. It downloads the model, 
# turns your text into tokens (numbers), and runs the model and converts the result to a label.