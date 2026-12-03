#wap to return the length of each word from the text

text="Python is a programming language"

new=text.split()
for i in new:
    print(i,":",len(i),end=' ')