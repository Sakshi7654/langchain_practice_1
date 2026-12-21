# if hame kisi input pe preprocessing karna hai, a function needs to be applied, so is fn ko runnable me change kardo taki it can be pass into chain

from langchain_core.runnables import RunnableLambda

def word_count(text):
    return len(text.split())


#1
counter = RunnableLambda(word_count)
print(counter.invoke("Honeybees are important insects"))   # 4


# 2
shout = RunnableLambda(lambda text: text.upper())
print(shout.invoke("hello"))   # HELLO